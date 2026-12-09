"""Read-only residual map dialog; fixed RMS scale, no image modifications."""
from PySide6.QtCore import Qt, QRectF
from PySide6.QtGui import QColor, QPainter, QPen
from PySide6.QtWidgets import QDialog, QWidget, QVBoxLayout, QComboBox, QLabel, QPushButton, QHBoxLayout


def cell_value(cell, channel):
    """Return eligible RMS, or None for insufficient/unsupported context."""
    import math
    if cell["status"] in ("insufficient_context","unsupported_region"):
        return None
    names = ("red_green","blue_green") if channel == "chroma" else (channel,)
    available = [cell["channels"][n] for n in names if n in cell["channels"]]
    if not available:
        return None
    return math.sqrt(sum(c["amplitude"]**2/2 for v in available
                         for c in v["components"] if c["supported"] and c["amplitude"]>1.))


class ResidualMapWidget(QWidget):
    def __init__(self, image, report, parent=None):
        super().__init__(parent)
        self.image = image
        self.report = report
        self.channel = "luma"
        self.setMinimumSize(300,300)

    def set_channel(self, channel):
        self.channel = channel
        self.update()

    def paintEvent(self,event):
        painter = QPainter(self)
        painter.fillRect(self.rect(), QColor("#151e29"))
        if self.image.isNull():
            return
        scale = min(self.width()/self.image.width(),self.height()/self.image.height())
        w,h = self.image.width()*scale,self.image.height()*scale
        left,top = (self.width()-w)/2,(self.height()-h)/2
        painter.drawImage(QRectF(left,top,w,h),self.image)
        for cell in self.report["cells"]:
            y0,y1,x0,x1 = cell["bounds"]
            rect = QRectF(left+x0*scale,top+y0*scale,(x1-x0)*scale,(y1-y0)*scale)
            value = cell_value(cell,self.channel)
            if value is None:
                color = QColor(110,110,120,160)
            elif value <= 0:
                color = QColor(40,145,130,65)
            else:
                f = min(1.,value/8.)
                color = QColor(int(75+180*f),int(170-110*f),45,150)
            painter.fillRect(rect,color)
            painter.setPen(QPen(QColor(255,255,255,120),1))
            painter.drawRect(rect)
            if rect.width()>30 and rect.height()>18:
                painter.setPen(QColor("white"))
                painter.drawText(rect,Qt.AlignmentFlag.AlignCenter,
                                 "—" if value is None else f"{value:.1f}")


class ResidualMapDialog(QDialog):
    def __init__(self,image,report,parent=None):
        super().__init__(parent)
        self.setWindowTitle("Mapa de resíduos periódicos")
        self.resize(800,650)
        layout = QVBoxLayout(self)
        self.selector = QComboBox()
        self.selector.addItem("Luminosidade","luma")
        self.selector.addItem("Cor combinada","chroma")
        self.selector.addItem("Vermelho – verde","red_green")
        self.selector.addItem("Azul – verde","blue_green")
        layout.addWidget(self.selector)
        self.map = ResidualMapWidget(image,report)
        layout.addWidget(self.map,1)
        self.summary = QLabel()
        self.summary.setWordWrap(True)
        layout.addWidget(self.summary)
        legend = QLabel("Verde: sem componente elegível | amarelo a vermelho: RMS crescente (0–8+) | cinza / —: sem contexto ou suporte. Valores em níveis de intensidade; não são probabilidade de dano.")
        legend.setWordWrap(True)
        layout.addWidget(legend)
        buttons = QHBoxLayout()
        close = QPushButton("Fechar sem confirmar")
        close.clicked.connect(self.reject)
        confirm = QPushButton("Confirmar revisão")
        confirm.clicked.connect(self.accept)
        buttons.addWidget(close)
        buttons.addWidget(confirm)
        layout.addLayout(buttons)
        self.selector.currentIndexChanged.connect(self._refresh)
        self._refresh()

    def _refresh(self,*args):
        channel = self.selector.currentData()
        self.map.set_channel(channel)
        values = [cell_value(c,channel) for c in self.map.report["cells"]]
        valid = [v for v in values if v is not None]
        eligible = sum(v>0 for v in valid)
        maximum = max(valid,default=0.)
        self.summary.setText(
            f"Período: {self.map.report['period']:.2f} px | "
            f"Grade: {self.map.report['rows']} × {self.map.report['columns']} | "
            f"Regiões elegíveis: {eligible}/{len(values)} | "
            f"Sem contexto/suporte: {len(values)-len(valid)} | RMS máximo: {maximum:.2f}. "
            "Mapa de evidência, não de deslocamento efetivamente aplicado.")


class ResidualComparisonWidget(QWidget):
    """Fixed-scale comparison of the same eligible components, not redetection."""
    def __init__(self, before, after, report, parent=None):
        super().__init__(parent)
        self.before, self.after, self.report = before, after, report
        self.channel, self.mode = "luma", "after"
        self.setMinimumSize(300,300)

    def paintEvent(self,event):
        painter = QPainter(self)
        painter.fillRect(self.rect(), QColor("#151e29"))
        image = self.before if self.mode == "before" else self.after
        if image.isNull():
            return
        scale = min(self.width()/image.width(),self.height()/image.height())
        w,h = image.width()*scale,image.height()*scale
        left,top = (self.width()-w)/2,(self.height()-h)/2
        painter.drawImage(QRectF(left,top,w,h),image)
        for region in self.report["regions"]:
            metric = region["channels"].get(self.channel)
            if metric is None:
                continue
            y0,y1,x0,x1 = region["bounds"]
            rect = QRectF(left+x0*scale,top+y0*scale,(x1-x0)*scale,(y1-y0)*scale)
            value = metric["before_rms" if self.mode == "before" else "after_rms"]
            if self.mode == "status":
                color = {"increased":QColor(220,60,60,165),
                         "persistent":QColor(220,165,45,150),
                         "below_threshold":QColor(40,145,130,90)}[metric["status"]]
            else:
                f = min(1.,value/8.)
                color = (QColor(40,145,130,90) if value<=1 else
                         QColor(int(75+180*f),int(170-110*f),45,150))
            painter.fillRect(rect,color)
            painter.setPen(QPen(QColor(255,255,255,120),1))
            painter.drawRect(rect)
            if rect.width()>42 and rect.height()>18:
                painter.setPen(QColor("white"))
                painter.drawText(rect,Qt.AlignmentFlag.AlignCenter,f"{value:.1f}")


class ResidualComparisonDialog(QDialog):
    """Read-only map for the current staged preview."""
    def __init__(self,before,after,report,parent=None):
        super().__init__(parent)
        self.setWindowTitle("Comparação regional de resíduos")
        self.resize(800,650)
        layout = QVBoxLayout(self)
        controls = QHBoxLayout()
        self.selector = QComboBox()
        for name,label in (("luma","Luminosidade"),("red_green","Vermelho – verde"),
                           ("blue_green","Azul – verde")):
            if any(name in r["channels"] for r in report["regions"]):
                self.selector.addItem(label,name)
        self.mode = QComboBox()
        for label,value in (("Antes da correção","before"),("Após a correção","after"),
                            ("Resíduos persistentes / intensificados","status")):
            self.mode.addItem(label,value)
        self.mode.setCurrentIndex(1)
        controls.addWidget(self.selector)
        controls.addWidget(self.mode)
        layout.addLayout(controls)
        self.map = ResidualComparisonWidget(before,after,report,self)
        layout.addWidget(self.map,1)
        self.summary = QLabel()
        self.summary.setWordWrap(True)
        layout.addWidget(self.summary)
        self.legend = QLabel()
        self.legend.setWordWrap(True)
        layout.addWidget(self.legend)
        close = QPushButton("Fechar")
        close.clicked.connect(self.accept)
        layout.addWidget(close)
        self.selector.currentIndexChanged.connect(self._refresh)
        self.mode.currentIndexChanged.connect(self._refresh)
        self._refresh()

    def _refresh(self,*args):
        channel,mode = self.selector.currentData(),self.mode.currentData()
        self.map.channel,self.map.mode = channel,mode
        self.map.update()
        metrics = [r["channels"][channel] for r in self.map.report["regions"]
                   if channel in r["channels"]]
        counts = {s:sum(m["status"]==s for m in metrics)
                  for s in ("below_threshold","persistent","increased")}
        self.summary.setText(
            f"Regiões comparadas: {len(metrics)} | Abaixo do limiar: {counts['below_threshold']} | "
            f"Persistentes: {counts['persistent']} | Intensificadas: {counts['increased']}")
        self.legend.setText(
            ("Verde: abaixo do limiar | amarelo: persistente | vermelho: intensificado."
             if mode=="status" else "Escala RMS fixa: verde até 1; amarelo a vermelho até 8+.") +
            " Sem sobreposição: região não comparada neste canal. "
            "Mede somente componentes originalmente elegíveis; não é uma nota de qualidade visual.")
