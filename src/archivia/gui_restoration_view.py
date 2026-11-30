"""Specialized restoration view; does not change the normal media viewer."""
from PySide6.QtCore import Signal, Qt, QTimer
from PySide6.QtGui import QColor, QPen, QPixmap
from PySide6.QtWidgets import QGraphicsView
from .gui_viewer import ZoomImageView


class RestorationView(ZoomImageView):
    position_changed = Signal(str)
    point_selected = Signal(float)
    view_changed = Signal()
    mask_point = Signal(float, float)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.measuring = False
        self.mask_editing = False
        self._overlay = None
        self._guides = []
        self.setMouseTracking(True)
        self.viewport().setMouseTracking(True)
        self.zoom_changed.connect(lambda _: self.view_changed.emit())
        for bar in (self.horizontalScrollBar(), self.verticalScrollBar()):
            bar.valueChanged.connect(lambda _: self.view_changed.emit())

    def set_measurement(self, enabled):
        self.measuring = enabled
        self.setDragMode(QGraphicsView.DragMode.NoDrag if enabled
                         else QGraphicsView.DragMode.ScrollHandDrag)
        self.viewport().setCursor(Qt.CursorShape.CrossCursor if enabled
                                  else Qt.CursorShape.OpenHandCursor)

    def set_mask_editing(self, enabled):
        self.mask_editing = enabled
        self.setDragMode(QGraphicsView.DragMode.NoDrag if enabled
                         else QGraphicsView.DragMode.ScrollHandDrag)
        self.viewport().setCursor(Qt.CursorShape.CrossCursor if enabled
                                  else Qt.CursorShape.OpenHandCursor)

    def show_mask(self, image=None):
        if self._overlay is not None:
            self.scene().removeItem(self._overlay)
            self._overlay = None
        if image is not None:
            self._overlay = self.scene().addPixmap(QPixmap.fromImage(image))
            self._overlay.setZValue(1)

    def clear_guides(self):
        for guide in self._guides:
            self.scene().removeItem(guide)
        self._guides.clear()

    def add_guide(self, y):
        pen = QPen(QColor("#ffdc57"))
        pen.setCosmetic(True)
        pen.setWidth(2)
        rect = self._pixmap_item.boundingRect()
        guide = self.scene().addLine(rect.left(), y, rect.right(), y, pen)
        guide.setZValue(2)
        self._guides.append(guide)

    def _image_position(self, event):
        point = self.mapToScene(event.position().toPoint())
        return point if self._has_image and self._pixmap_item.boundingRect().contains(point) else None

    def mouseMoveEvent(self, event):
        point = self._image_position(event)
        self.position_changed.emit(f"X: {point.x():.1f}  Y: {point.y():.1f}" if point else "X: —  Y: —")
        super().mouseMoveEvent(event)

    def mousePressEvent(self, event):
        if self.mask_editing and event.button() == Qt.MouseButton.LeftButton:
            point = self._image_position(event)
            if point is not None:
                self.mask_point.emit(point.x(), point.y())
            event.accept()
            return
        if self.measuring and event.button() == Qt.MouseButton.LeftButton:
            point = self._image_position(event)
            if point is not None:
                self.point_selected.emit(point.y())
            event.accept()
            return
        super().mousePressEvent(event)

    def replace_image(self, image):
        """Replace same-size preview without resetting zoom or center."""
        from PySide6.QtGui import QPixmap
        self._pixmap_item.setPixmap(QPixmap.fromImage(image))
        self.viewport().update()

    def match_view(self, source):
        if not self._has_image or not source._has_image:
            return
        center = source.mapToScene(source.viewport().rect().center())
        self._fit_mode = source._fit_mode
        self._zoom_relative = source._zoom_relative
        self.setTransform(source.transform())
        self.centerOn(center)
