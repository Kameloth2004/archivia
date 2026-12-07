"""Read-only review of phase-folded regional evidence."""
from PySide6.QtCore import Qt, QPointF
from PySide6.QtGui import QColor, QPainter, QPen, QPolygonF, QPixmap
from PySide6.QtWidgets import (QDialog, QWidget, QVBoxLayout, QComboBox,
                               QLabel, QPushButton, QHBoxLayout, QSizePolicy)


def eligible_profiles(report, mode, channel):
    names = {"both":("luma","red_green","blue_green"),
             "luma":("luma",),"chroma":("red_green","blue_green")}[channel]
    flag = "remaining_supported" if mode=="remaining" else "supported"
    return [(cell,name,metric) for cell in report["cells"]
            for name,metric in cell["channels"].items()
            if name in names and metric[flag]]


class ProfileChart(QLabel):
    """Render into an explicit pixmap, independent of widget paint styling."""
    def __init__(self,parent=None):
        super().__init__(parent)
        self._profile_metric = None
        self.setMinimumHeight(220)
        self.setSizePolicy(QSizePolicy.Policy.Ignored,QSizePolicy.Policy.Expanding)
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setAccessibleName("Gráfico do perfil periódico")

    def set_metric(self,metric):
        self._profile_metric = metric
        self._render()

    def resizeEvent(self,event):
        super().resizeEvent(event)
        self._render()

    def _render(self):
        width,height = max(1,self.width()),max(1,self.height())
        pixmap = QPixmap(width,height)
        pixmap.fill(QColor("#151e29"))
        painter = QPainter(pixmap)
        try:
            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
            if self._profile_metric is None:
                painter.setPen(QColor("#c4cfdd"))
                painter.drawText(pixmap.rect(),Qt.AlignmentFlag.AlignCenter,"Nenhum perfil disponível")
            else:
                keys = ("profile","modeled_profile","remaining_profile")
                peak = max(1.,max(abs(v) for k in keys for v in self._profile_metric[k]))
                left,top = 58,16
                w,h = max(1,width-left-24),max(1,height-top-36)
                for i in range(5):
                    y = top+h*i/4
                    x = left+w*i/4
                    painter.setPen(QPen(QColor("#425063"),1))
                    painter.drawLine(QPointF(left,y),QPointF(left+w,y))
                    painter.drawLine(QPointF(x,top),QPointF(x,top+h))
                    painter.setPen(QColor("#c4cfdd"))
                    painter.drawText(QPointF(4,y+4),f"{peak*(1-i/2):.1f}")
                    painter.drawText(QPointF(x-9,top+h+19),f"{i*90}°")
                for key,color in zip(keys,("#63b9dd","#55bc94","#e6b65c")):
                    values = self._profile_metric[key]
                    points = [QPointF(left+w*i/len(values),top+h*(.5-v/(2*peak)))
                              for i,v in enumerate(values+[values[0]])]
                    painter.setPen(QPen(QColor(color),2))
                    painter.drawPolyline(QPolygonF(points))
        finally:
            painter.end()
        self.setPixmap(pixmap)


class ProfileReviewDialog(QDialog):
    def __init__(self,report,mode,channel,parent=None):
        super().__init__(parent)
        self.setWindowTitle("Revisão do perfil periódico")
        self.resize(760,460)
        self.entries = eligible_profiles(report,mode,channel)
        layout = QVBoxLayout(self)
        intro = QLabel(f"Período: {report['period']:.2f} px | "
                       f"Ordens representadas: {report['modeled_orders']} | "
                       f"Regiões/canais elegíveis: {len(self.entries)}")
        intro.setWordWrap(True)
        layout.addWidget(intro)
        self.selector = QComboBox()
        labels = {"luma":"Luminosidade","red_green":"R−G","blue_green":"B−G"}
        for cell,name,metric in self.entries:
            self.selector.addItem(f"Linha {cell['row']+1}, coluna {cell['column']+1} — {labels[name]}")
        layout.addWidget(self.selector)
        self.chart = ProfileChart()
        layout.addWidget(self.chart,1)
        legend = QLabel("Azul: perfil completo | verde: ordens representadas | amarelo: complemento. "
                        "Evidência periódica não comprova dano; revise antes de corrigir.")
        legend.setWordWrap(True)
        layout.addWidget(legend)
        self.summary = QLabel()
        self.summary.setWordWrap(True)
        layout.addWidget(self.summary)
        buttons = QHBoxLayout()
        close = QPushButton("Fechar sem confirmar")
        close.clicked.connect(self.reject)
        confirm = QPushButton("Confirmar revisão")
        confirm.setEnabled(bool(self.entries))
        confirm.clicked.connect(self.accept)
        buttons.addWidget(close)
        buttons.addWidget(confirm)
        layout.addLayout(buttons)
        self.selector.currentIndexChanged.connect(self._refresh)
        self._refresh()

    def _refresh(self,*args):
        index = self.selector.currentIndex()
        if not 0<=index<len(self.entries):
            self.chart.set_metric(None)
            self.summary.setText("Nenhum perfil elegível para o modo e os canais escolhidos.")
            return
        _,_,m = self.entries[index]
        self.chart.set_metric(m)
        self.summary.setText(f"RMS completo: {m['full_rms']:.2f} | "
            f"Representado: {m['modeled_rms']:.2f} | Complementar: {m['remaining_rms']:.2f} | "
            f"Ciclos por metade: {m['cycles']} | Dispersão: {m['cycle_scatter_rms']:.2f} | "
            f"Dispersão complementar: {m['remaining_cycle_scatter_rms']:.2f}")
