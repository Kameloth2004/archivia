"""Qt charts for the restoration dialog."""
from PySide6.QtCore import Qt, QPointF
from PySide6.QtGui import QColor, QPainter, QPen, QPolygonF
from PySide6.QtWidgets import QWidget, QComboBox


class ChannelField(QComboBox):
    """Numeric field protocol shared with the filter parameter form."""
    def __init__(self):
        super().__init__()
        self.addItems(["RGB", "Vermelho", "Verde", "Azul"])
        self.valueChanged = self.currentIndexChanged

    def value(self):
        return self.currentIndex()

    def setValue(self, value):
        self.setCurrentIndex(int(value))

    def minimum(self):
        return 0

    def maximum(self):
        return 3


class HistogramChart(QWidget):
    def __init__(self, original, result, parent=None):
        super().__init__(parent)
        self.original = original
        self.result = result
        self.channel = "Y"
        self.setMinimumSize(580, 280)

    def set_channel(self, channel):
        self.channel = channel
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.fillRect(self.rect(), QColor("#ffffff"))
        colors = {"R":"#b32c30", "G":"#168146", "B":"#285ab9", "Y":"#34495e"}
        left, right, top, bottom = 45, self.width()-15, 30, self.height()-30
        a, b = self.original[self.channel], self.result[self.channel]
        maximum = max(1, int(a.max()), int(b.max()))
        painter.setPen(QColor("#777777"))
        painter.drawLine(left,top,left,bottom)
        painter.drawLine(left,bottom,right,bottom)
        painter.drawText(4,top+4,str(maximum))
        painter.drawText(left,bottom+16,"0")
        painter.drawText(right-22,bottom+16,"255")
        for values, style in ((a,Qt.PenStyle.DashLine),(b,Qt.PenStyle.SolidLine)):
            pen = QPen(QColor(colors[self.channel]), 1.5, style)
            painter.setPen(pen)
            points = [QPointF(left+i*(right-left)/255,bottom-int(v)*(bottom-top)/maximum)
                      for i,v in enumerate(values)]
            painter.drawPolyline(QPolygonF(points))
        painter.setPen(QColor("#34495e"))
        painter.drawText(left,18,"Original: tracejado | Resultado: contínuo")
        painter.end()


class CurveChart(QWidget):
    def __init__(self,parent=None):
        super().__init__(parent)
        self.values = None
        self.setMinimumSize(260,110)

    def set_values(self,values):
        self.values = values
        self.update()

    def paintEvent(self,event):
        painter = QPainter(self)
        painter.fillRect(self.rect(),QColor("#ffffff"))
        x,y,w,h = 24,10,self.width()-40,self.height()-30
        painter.setPen(QColor("#b5bdc3"))
        for i in range(5):
            painter.drawLine(int(x+w*i/4),y,int(x+w*i/4),y+h)
            painter.drawLine(x,int(y+h*i/4),x+w,int(y+h*i/4))
        painter.setPen(QPen(QColor("#999999"),1,Qt.PenStyle.DashLine))
        painter.drawLine(x,y+h,x+w,y)
        if self.values is not None:
            painter.setPen(QPen(QColor("#13748a"),2))
            points = [QPointF(x+w*i/255,y+h-h*v/255)
                      for i,v in zip((0,64,128,192,255),self.values)]
            painter.drawPolyline(QPolygonF(points))
            for point in points:
                painter.drawEllipse(point,3,3)
        painter.setPen(QColor("#34495e"))
        painter.drawText(x,y+h+16,"Entrada: 0 – 255")
        painter.end()
