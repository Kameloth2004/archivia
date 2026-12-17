"""Specialized restoration view; does not change the normal media viewer."""
from PySide6.QtCore import Signal, Qt, QPointF, QRectF, QEvent
from PySide6.QtGui import QColor, QPen, QPixmap
from PySide6.QtWidgets import QGraphicsView
from .gui_viewer import ZoomImageView
from .restoration_masks import brush_bounds


class RestorationView(ZoomImageView):
    position_changed = Signal(str)
    point_selected = Signal(float)
    view_changed = Signal()
    mask_point = Signal(float, float)
    mask_segment = Signal(float, float, float, float)
    mask_shape = Signal(float, float, float, float, str)
    color_sample = Signal(float, float)
    stroke_finished = Signal()
    clone_source_selected = Signal(float, float)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.measuring = False
        self.mask_editing = False
        self._brush_width = 3
        self._brush_horizontal = False
        self._brush_pos = None
        self._selection_shape = 'freehand'
        self._shape_start = None
        self._shape_end = None
        self._last_stroke = None
        self._stroke_active = False
        self.clone_mode = False
        self.clone_source = None
        self.clone_offset = None
        self.picking_clone_source = False
        self._clone_area = None
        self._show_clone_area = False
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
        if not enabled:
            self.finish_stroke()
            self._brush_pos = None
            self._last_stroke = None
        self.viewport().setCursor(Qt.CursorShape.ArrowCursor if enabled
                                  else Qt.CursorShape.OpenHandCursor)
        self.viewport().update()

    def finish_stroke(self):
        self._shape_start = None
        self._shape_end = None
        self.viewport().update()
        if self._stroke_active:
            self._stroke_active = False
            self._last_stroke = None
            self.stroke_finished.emit()

    def set_selection_shape(self, shape):
        if shape not in ("freehand","line","rectangle","ellipse","color"):
            raise ValueError("Unknown selection shape")
        if self._selection_shape != shape:
            self.finish_stroke()
            self._selection_shape = shape
        self.viewport().update()

    def set_brush(self, width, horizontal=False):
        self._brush_width = width
        self._brush_horizontal = horizontal
        self.viewport().update()

    def viewportEvent(self, event):
        if event.type() in (QEvent.Type.UngrabMouse, QEvent.Type.WindowDeactivate):
            self.finish_stroke()
        if event.type() == QEvent.Type.Leave:
            self._brush_pos = None
            self._last_stroke = None
            if self.mask_editing:
                self.viewport().setCursor(Qt.CursorShape.ArrowCursor)
            self.viewport().update()
        return super().viewportEvent(event)

    def set_clone_mode(self, enabled):
        self.clone_mode = enabled
        self._update_clone_area_visibility()
        self.viewport().update()

    def set_clone_offset(self, offset):
        self.clone_offset = offset
        self._update_clone_area_visibility()
        self.viewport().update()

    def set_clone_area(self, image=None, x=0, y=0):
        if self._clone_area is not None:
            self.scene().removeItem(self._clone_area)
            self._clone_area = None
        if image is not None:
            self._clone_area = self.scene().addPixmap(QPixmap.fromImage(image))
            self._clone_area.setOffset(x, y)
            self._clone_area.setZValue(0.5)
            self._update_clone_area_visibility()

    def set_clone_area_visible(self, visible):
        self._show_clone_area = visible
        self._update_clone_area_visibility()

    def _update_clone_area_visibility(self):
        if self._clone_area is not None:
            self._clone_area.setVisible(
                self._show_clone_area and self.clone_mode and self.clone_offset is None
            )

    def drawForeground(self, painter, rect):
        super().drawForeground(painter, rect)
        if not self.mask_editing or self._selection_shape == "color":
            return
        if self._shape_start is not None and self._shape_end is not None:
            painter.save()
            painter.setClipRect(self._pixmap_item.boundingRect())
            a,b = self._shape_start,self._shape_end
            pen = QPen(QColor("#ff9188"), 2)
            pen.setCosmetic(True)
            painter.setPen(pen)
            if self._selection_shape == "line":
                pen.setCosmetic(False)
                pen.setWidthF(self._brush_width)
                pen.setCapStyle(Qt.PenCapStyle.RoundCap)
                pen.setColor(QColor(255,65,40,150))
                painter.setPen(pen)
                painter.drawLine(a,b)
            else:
                import math
                x0,x1 = sorted((math.floor(a.x()),math.floor(b.x())))
                y0,y1 = sorted((math.floor(a.y()),math.floor(b.y())))
                bounds = QRectF(x0,y0,x1-x0+1,y1-y0+1)
                painter.setBrush(QColor(255,65,40,100))
                if self._selection_shape == "rectangle":
                    painter.drawRect(bounds)
                else:
                    painter.drawEllipse(bounds)
            painter.restore()
            return
        bounds = self._pixmap_item.boundingRect()
        point = self.mapToScene(self._brush_pos) if self._brush_pos is not None else None
        if self.clone_mode and self.clone_source is not None:
            self._draw_clone_marker(painter, bounds, *self.clone_source)
            if self.clone_offset is not None and point is not None:
                ox, oy = self.clone_offset
                sx, sy = int(point.x()) + ox, int(point.y()) + oy
                if (sx, sy) != self.clone_source:
                    self._draw_clone_marker(painter, bounds, sx, sy)
        if point is None or not bounds.contains(point) or self._selecting_clone_source():
            return
        x, y, w, h = brush_bounds(point.x(), point.y(), self._brush_width)
        shape = QRectF(x, y, w, h)
        if self._brush_horizontal:
            shape = QRectF(bounds.left(), y, bounds.width(), h)
        painter.save()
        painter.setClipRect(bounds)
        painter.setBrush(Qt.BrushStyle.NoBrush)
        for color, thickness in (("#101010", 3), ("#ffffff", 1)):
            pen = QPen(QColor(color))
            pen.setCosmetic(True)
            pen.setWidth(thickness)
            painter.setPen(pen)
            if self._brush_horizontal:
                painter.drawRect(shape)
            else:
                painter.drawEllipse(shape)
        painter.restore()

    def _draw_clone_marker(self, painter, bounds, x, y):
        painter.save()
        painter.setClipRect(bounds)
        painter.setBrush(Qt.BrushStyle.NoBrush)
        shape = QRectF(*brush_bounds(x, y, self._brush_width))
        center = QPointF(x + 0.5, y + 0.5)
        pen = QPen(QColor("#00e5ff"), 2)
        pen.setCosmetic(True)
        painter.setPen(pen)
        painter.drawEllipse(shape)
        painter.drawPoint(center)
        painter.restore()

    def _selecting_clone_source(self):
        return self.clone_mode and (self.picking_clone_source or self.clone_source is None)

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
        bounds = self._pixmap_item.boundingRect()
        if (self._has_image and bounds.left() <= point.x() < bounds.right()
                and bounds.top() <= point.y() < bounds.bottom()):
            return point
        return None

    def mouseMoveEvent(self, event):
        point = self._image_position(event)
        if self.mask_editing:
            self._brush_pos = event.position().toPoint() if point is not None else None
            cursor = Qt.CursorShape.ArrowCursor
            if point is not None:
                cursor = (Qt.CursorShape.CrossCursor
                          if self._selection_shape == "color" or self._selecting_clone_source()
                          else Qt.CursorShape.BlankCursor)
            self.viewport().setCursor(cursor)
            self.viewport().update()
        self.position_changed.emit(f"X: {point.x():.1f}  Y: {point.y():.1f}" if point else "X: —  Y: —")
        if self.mask_editing and self._shape_start is not None:
            if event.buttons() & Qt.MouseButton.LeftButton:
                self._shape_end = self._clamped_image_position(event)
                self.viewport().update()
            else:
                self.finish_stroke()
            event.accept()
            return
        if self.mask_editing and self._stroke_active and event.buttons() & Qt.MouseButton.LeftButton:
            if point is not None:
                previous = self._last_stroke or point
                self.mask_segment.emit(previous.x(), previous.y(), point.x(), point.y())
                self._last_stroke = point
            else:
                self._last_stroke = None
            event.accept()
            return
        self.finish_stroke()
        self._last_stroke = None
        if self.mask_editing:
            event.accept()
            return
        super().mouseMoveEvent(event)

    def mousePressEvent(self, event):
        button = event.button()
        clone_right_click = self.clone_mode and button == Qt.MouseButton.RightButton
        if self.mask_editing and (button == Qt.MouseButton.LeftButton or clone_right_click):
            point = self._image_position(event)
            if point is not None and not (clone_right_click and self._stroke_active):
                self.finish_stroke()
                if self.clone_mode and (clone_right_click or self._selecting_clone_source()
                                        or event.modifiers() & Qt.KeyboardModifier.AltModifier):
                    self.clone_source_selected.emit(point.x(), point.y())
                    event.accept()
                    return
                if not self.clone_mode and self._selection_shape == "color":
                    self.color_sample.emit(point.x(),point.y())
                    event.accept()
                    return
                if not self.clone_mode and self._selection_shape != "freehand":
                    self._shape_start = point
                    self._shape_end = point
                    self.viewport().update()
                    event.accept()
                    return
                self._stroke_active = True
                self._last_stroke = point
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

    def _clamped_image_position(self,event):
        point = self.mapToScene(event.position().toPoint())
        bounds = self._pixmap_item.boundingRect()
        return QPointF(max(bounds.left(),min(point.x(),bounds.right()-1e-6)),
                       max(bounds.top(),min(point.y(),bounds.bottom()-1e-6)))

    def mouseReleaseEvent(self, event):
        if self.mask_editing and self.clone_mode and event.button() == Qt.MouseButton.RightButton:
            event.accept()
            return
        if self.mask_editing and event.button() == Qt.MouseButton.LeftButton:
            if self._shape_start is not None:
                a,b = self._shape_start,self._clamped_image_position(event)
                shape = self._selection_shape
                self.finish_stroke()
                self.mask_shape.emit(a.x(),a.y(),b.x(),b.y(),shape)
            else:
                if self.clone_mode and self._stroke_active:
                    point = self._image_position(event)
                    if point is not None and point != self._last_stroke:
                        previous = self._last_stroke or point
                        self.mask_segment.emit(previous.x(), previous.y(), point.x(), point.y())
                self.finish_stroke()
            event.accept()
            return
        super().mouseReleaseEvent(event)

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
