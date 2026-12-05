"""Presentation components for the restoration workspace."""
from PySide6.QtCore import Qt, Signal, QPointF
from PySide6.QtGui import QColor, QIcon, QPainter, QPalette, QPen, QPixmap, QPolygonF
from PySide6.QtWidgets import (QAbstractSpinBox, QDoubleSpinBox, QHBoxLayout,
    QLabel, QScrollArea, QSlider, QTreeWidget, QTreeWidgetItem, QVBoxLayout, QWidget)

TOOL_GROUPS = (
    ("Danos físicos", "repair", ("Linhas horizontais (regional)", "Linhas horizontais (FFT)", "Linhas horizontais (adaptativo)",
        "Interpolação de linhas", "Poeira e partículas", "Riscos e arranhões")),
    ("Cores", "color", ("Manchas cromáticas", "Equilíbrio de branco", "Cores", "Conversão monocromática")),
    ("Luz e contraste", "tone", ("Ajustes tonais", "Níveis RGB", "Curvas RGB",
        "Contraste local (CLAHE)", "Iluminação desigual")),
    ("Detalhes e textura", "detail", ("Redução de ruído", "Nitidez seletiva",
        "Desfoque seletivo", "Redução de granulação", "Correção de desfoque")),
    ("Reconstrução manual", "brush", ("Pincel de clonagem",)),
)

DARK_STYLE = """
QDialog { background: #171c24; color: #e2e8f0; font-family: "Segoe UI"; font-size: 12px; }
QWidget { color: #e2e8f0; }
QLabel { color: #c4cfdd; }
QLabel[role="section"] { color: #eef4fa; font-weight: 600; font-size: 13px; }
QLabel[role="heading"] { color: #f3f7fc; font-weight: 600; font-size: 17px; }
QLabel[role="muted"] { color: #a1afbf; font-size: 11px; }
QWidget#restorationSidebar, QWidget#restorationInspector { background: #212936; border-radius: 6px; }
QWidget#restorationCanvas { background: #121820; border-radius: 6px; }
QPushButton { background: #303c4b; border: 1px solid #455468; border-radius: 5px;
    padding: 6px 9px; min-height: 19px; color: #edf3fa; }
QPushButton:hover { background: #3c4d60; border-color: #6c8ba4; }
QPushButton:pressed, QPushButton:checked { background: #16485a; border-color: #42c1d2; }
QPushButton[primary="true"] { background: #14788c; border-color: #34a8bc; color: white; font-weight: 600; }
QPushButton[primary="true"]:hover { background: #198a9f; }
QPushButton:disabled { color: #788596; background: #26303c; border-color: #364252; }
QComboBox, QSpinBox, QDoubleSpinBox, QPlainTextEdit {
    background: #141c26; color: #eaf2fa; border: 1px solid #465568; border-radius: 4px; padding: 5px; }
QComboBox:focus, QSpinBox:focus, QDoubleSpinBox:focus { border-color: #51c4d6; }
QComboBox QAbstractItemView { background: #222d3a; color: #eef5fb; selection-background-color: #225469; }
QSlider::groove:horizontal { height: 5px; background: #465466; border-radius: 2px; }
QSlider::sub-page:horizontal { background: #41b6ca; border-radius: 2px; }
QSlider::handle:horizontal { background: #e8f7fa; border: 1px solid #41b6ca; width: 13px;
    margin: -5px 0; border-radius: 7px; }
QSlider::handle:horizontal:hover { background: #82dfeb; }
QSlider::sub-page:horizontal:disabled { background: #627181; }
QSlider::handle:horizontal:disabled { background: #82909c; border-color: #627181; }
QTreeWidget { background: #212936; border: none; outline: none; padding: 2px; }
QTreeWidget::item { padding: 6px 3px; min-height: 18px; }
QTreeWidget::item:hover { background: #303d4e; }
QTreeWidget::item:selected { background: #174e60; color: #f0fcff; }
QTreeWidget::item:disabled { color: #758395; }
QTabWidget::pane { background: #1c2430; border: 1px solid #344254; border-radius: 4px; }
QTabBar::tab { color: #acbbcc; background: #1a222e; padding: 7px 11px; }
QTabBar::tab:selected { color: #e7fbff; background: #314252; border-bottom: 2px solid #40b8ca; }
QScrollArea { border: none; background: transparent; }
QScrollArea#restorationScrollArea, QWidget#restorationScrollViewport,
QWidget#restorationScrollPage { background-color: #1c2430; }
QWidget#restorationScrollPage QSpinBox QLineEdit,
QWidget#restorationScrollPage QDoubleSpinBox QLineEdit {
    background-color: #141c26; color: #eaf2fa; border: none;
    selection-background-color: #225469; selection-color: #ffffff;
}
QWidget#restorationScrollPage QLineEdit:disabled { color: #8392a4; }
QScrollBar:vertical { background: #1b2430; width: 10px; margin: 0; }
QScrollBar::handle:vertical { background: #4c6075; min-height: 24px; border-radius: 5px; }
QScrollBar:horizontal { background: #1b2430; height: 10px; margin: 0; }
QScrollBar::handle:horizontal { background: #4c6075; min-width: 24px; border-radius: 5px; }
QScrollBar::add-line, QScrollBar::sub-line { width: 0; height: 0; }
QScrollBar::add-page, QScrollBar::sub-page { background: #1b2430; }
QSplitter::handle { background: #364353; }
QToolTip { background: #303e4e; color: #f3f8ff; border: 1px solid #62778b; }
"""


def heading(text, role="section"):
    label = QLabel(text)
    label.setProperty("role", role)
    return label


def scroll_page():
    area = QScrollArea()
    area.setObjectName("restorationScrollArea")
    area.setWidgetResizable(True)
    area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
    viewport = area.viewport()
    viewport.setObjectName("restorationScrollViewport")
    content = QWidget()
    content.setObjectName("restorationScrollPage")
    for widget in (viewport, content):
        palette = widget.palette()
        palette.setColor(QPalette.ColorRole.Window, QColor("#1c2430"))
        palette.setColor(QPalette.ColorRole.Base, QColor("#1c2430"))
        palette.setColor(QPalette.ColorRole.WindowText, QColor("#e2e8f0"))
        palette.setColor(QPalette.ColorRole.Text, QColor("#e2e8f0"))
        widget.setPalette(palette)
        widget.setAutoFillBackground(True)
    layout = QVBoxLayout(content)
    layout.setContentsMargins(8,8,8,8)
    layout.setSpacing(9)
    area.setWidget(content)
    return area, layout


def slider_field(label, field):
    """Wrap the existing numeric control; its value remains the source of truth."""
    container = QWidget()
    layout = QVBoxLayout(container)
    layout.setContentsMargins(0,0,0,0)
    layout.setSpacing(3)
    row = QHBoxLayout()
    caption = QLabel(label)
    caption.setBuddy(field)
    row.addWidget(caption,1)
    field.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.UpDownArrows)
    field.setAlignment(Qt.AlignmentFlag.AlignRight)
    field.setFixedWidth(100)
    field.setMinimumHeight(30)
    field.setKeyboardTracking(False)
    field.setAccessibleName(label)
    field.setStyleSheet("""
        QSpinBox, QDoubleSpinBox {
            background-color: #141c26; color: #eaf2fa;
            border: 1px solid #465568; border-radius: 4px; padding: 2px;
        }
        QSpinBox:focus, QDoubleSpinBox:focus { border-color: #51c4d6; }
    """)
    editor = field.lineEdit()
    editor.setTextMargins(0, 0, 0, 0)
    editor.setStyleSheet("""
        QLineEdit { background-color: #141c26; color: #eaf2fa;
            border: none; padding: 0px; margin: 0px;
            selection-background-color: #225469; selection-color: #ffffff; }
        QLineEdit:disabled { color: #8392a4; }
    """)
    palette = editor.palette()
    for group in (QPalette.ColorGroup.Active, QPalette.ColorGroup.Inactive,
                  QPalette.ColorGroup.Disabled):
        palette.setColor(group, QPalette.ColorRole.Base, QColor("#141c26"))
        palette.setColor(group, QPalette.ColorRole.Text,
                         QColor("#8392a4" if group == QPalette.ColorGroup.Disabled else "#eaf2fa"))
    editor.setPalette(palette)
    row.addWidget(field)
    layout.addLayout(row)
    scale = 10 ** field.decimals() if isinstance(field,QDoubleSpinBox) else 1
    bar = QSlider(Qt.Orientation.Horizontal)
    bar.setAccessibleName(label + " — barra de ajuste")
    bar.setRange(round(field.minimum()*scale),round(field.maximum()*scale))
    bar.setSingleStep(max(1,round(field.singleStep()*scale)))
    bar.setPageStep(max(bar.singleStep(),round((bar.maximum()-bar.minimum())/10)))
    bar.setValue(round(field.value()*scale))
    def from_slider(value):
        field.setValue(value/scale if scale>1 else value)
    def from_field(value):
        previous = bar.blockSignals(True)
        bar.setValue(round(value*scale))
        bar.blockSignals(previous)
    bar.valueChanged.connect(from_slider)
    field.valueChanged.connect(from_field)
    layout.addWidget(bar)
    return container, bar


def tool_icon(kind):
    pixmap = QPixmap(20,20)
    pixmap.fill(Qt.GlobalColor.transparent)
    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    pen = QPen(QColor("#67c7d9"),1.6)
    pen.setCapStyle(Qt.PenCapStyle.RoundCap)
    pen.setJoinStyle(Qt.PenJoinStyle.RoundJoin)
    painter.setPen(pen)
    if kind == "repair":
        painter.drawRoundedRect(3,6,14,8,3,3)
        painter.drawLine(8,6,8,14); painter.drawLine(12,6,12,14)
    elif kind == "color":
        painter.drawEllipse(3,3,9,9); painter.drawEllipse(8,3,9,9); painter.drawEllipse(6,8,9,9)
    elif kind == "tone":
        for x,y in ((5,7),(10,13),(15,5)):
            painter.drawLine(x,3,x,17); painter.drawEllipse(x-2,y-2,4,4)
    elif kind == "detail":
        painter.drawRect(4,4,12,12); painter.drawEllipse(7,7,6,6)
    else:
        painter.drawLine(5,15,15,5); painter.drawPolygon(QPolygonF(
            [QPointF(3,17),QPointF(4,12),QPointF(8,16)]))
    painter.end()
    return QIcon(pixmap)


class ToolNavigator(QTreeWidget):
    selected = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setHeaderHidden(True)
        self.setIndentation(12)
        self.setUniformRowHeights(True)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self._items = {}
        for label, kind, names in TOOL_GROUPS:
            parent_item = QTreeWidgetItem(self,[label])
            parent_item.setIcon(0,tool_icon(kind))
            parent_item.setFlags(parent_item.flags() & ~Qt.ItemFlag.ItemIsSelectable)
            font = parent_item.font(0)
            font.setBold(True)
            parent_item.setFont(0,font)
            for name in names:
                item = QTreeWidgetItem(parent_item,[name])
                item.setToolTip(0,name)
                self._items[name] = item
            parent_item.setExpanded(True)
        self.currentItemChanged.connect(self._changed)

    def _changed(self, item, _previous):
        if item is not None and item.parent() is not None:
            self.selected.emit(item.text(0))

    def select_tool(self,name):
        item = self._items.get(name)
        if item is not None:
            previous = self.blockSignals(True)
            item.parent().setExpanded(True)
            self.setCurrentItem(item)
            self.scrollToItem(item)
            self.blockSignals(previous)
