"""Exercise clone mode through the restoration navigator and Qt events."""
import os
from pathlib import Path
import unittest
from unittest.mock import patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
try:
    import numpy as np
    from PySide6.QtCore import QEvent, QPoint, QPointF, Qt
    from PySide6.QtTest import QTest
    from PySide6.QtWidgets import QApplication, QDialog
    from archivia.gui_restoration import RestorationDialog
except ImportError:
    QApplication = None


@unittest.skipIf(QApplication is None, "Optional GUI/restoration dependencies unavailable")
class CloneGuiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        with patch.object(RestorationDialog, "_start"):
            self.dialog = RestorationDialog(Path("."), Path("synthetic.png"), (0, 0))
        self.addCleanup(self.dispose_dialog)
        self.image = np.zeros((96, 128, 4), dtype=np.uint8)
        self.image[:, :48, :3] = (220, 100, 50)
        self.image[:, :, 3] = 255
        self.dialog._loaded(self.image)
        self.dialog.show()
        self.app.processEvents()
        navigator = self.dialog.navigator
        navigator.setCurrentItem(navigator._items["Pincel de clonagem"])
        self.view = self.dialog.after
        self.view.actual_size()
        self.app.processEvents()

    def dispose_dialog(self):
        QDialog.reject(self.dialog)
        self.dialog.deleteLater()
        self.app.processEvents()

    def point(self, x, y):
        return self.view.mapFromScene(QPointF(x, y))

    def click_image(self, x, y, modifiers=Qt.KeyboardModifier.NoModifier):
        QTest.mouseClick(self.view.viewport(), Qt.MouseButton.LeftButton, modifiers, self.point(x, y))

    def test_select_paint_undo_and_redo_with_protection(self):
        dialog = self.dialog
        self.assertTrue(self.view.clone_mode)
        dialog.clone_pick_source.click()
        self.click_image(20, 40)
        self.assertEqual(self.view.clone_source, (20, 40))
        self.assertFalse(dialog._session.can_undo)

        dialog.protect_width.setValue(5)
        dialog.protect_mode.setCurrentIndex(1)
        self.click_image(87, 40)
        protected = dialog._protection.copy()
        self.assertTrue(protected[40, 87])
        self.assertFalse(self.view.clone_mode)
        dialog.protect_mode.setCurrentIndex(0)
        self.assertTrue(self.view.clone_mode)
        self.assertEqual(self.view.clone_source, (20, 40))

        self.click_image(88, 40)
        applied = dialog._session.current.copy()
        np.testing.assert_array_equal(applied[protected], self.image[protected])
        np.testing.assert_array_equal(applied[40, 90], (220, 100, 50, 255))
        self.assertEqual(len(dialog._session.history), 2)
        overlay = self.view._clone_area
        self.assertTrue(overlay.isVisible())
        QApplication.sendEvent(self.view.viewport(), QEvent(QEvent.Type.Leave))
        self.assertTrue(overlay.isVisible())
        offset = overlay.offset().toPoint()
        pixels = overlay.pixmap().toImage()
        self.assertGreater(pixels.pixelColor(QPoint(90, 40) - offset).alpha(), 0)
        self.assertEqual(pixels.pixelColor(QPoint(88, 40) - offset).alpha(), 0)

        QTest.keyClick(self.view, Qt.Key.Key_Z, Qt.KeyboardModifier.ControlModifier)
        np.testing.assert_array_equal(dialog._session.current, self.image)
        np.testing.assert_array_equal(dialog._protection, protected)
        self.assertEqual(self.view.clone_source, (20, 40))
        self.assertIsNone(self.view._clone_area)
        QTest.keyClick(self.view, Qt.Key.Key_Y, Qt.KeyboardModifier.ControlModifier)
        np.testing.assert_array_equal(dialog._session.current, applied)
        self.assertTrue(self.view._clone_area.isVisible())
        dialog.clone_show_area.setChecked(False)
        self.assertIsNone(self.view._clone_area)
        np.testing.assert_array_equal(dialog._session.current, applied)

        dialog.protect_mode.setCurrentIndex(1)
        QTest.keyClick(self.view, Qt.Key.Key_Z, Qt.KeyboardModifier.ControlModifier)
        self.assertIsNone(dialog._protection)
        np.testing.assert_array_equal(dialog._session.current, applied)

    def test_first_click_and_alt_select_source_without_creating_history(self):
        self.click_image(20, 40)
        self.assertEqual(self.view.clone_source, (20, 40))
        self.click_image(26, 44, Qt.KeyboardModifier.AltModifier)
        self.assertEqual(self.view.clone_source, (26, 44))
        self.assertFalse(self.dialog._session.can_undo)

        viewport = self.view.viewport()
        QApplication.sendEvent(viewport, QEvent(QEvent.Type.Leave))
        self.assertIsNone(self.view._brush_pos)
        rendered = viewport.grab().toImage()
        center = self.point(26, 44)
        marker_colors = {
            rendered.pixelColor(center + QPoint(dx, dy)).getRgb()[:3]
            for dx in range(-2, 3) for dy in range(-2, 3)
        }
        self.assertIn((0, 229, 255), marker_colors)

    def test_right_click_replaces_source_without_changing_applied_strokes(self):
        viewport = self.view.viewport()
        session = self.dialog._session
        QTest.mouseClick(viewport, Qt.MouseButton.RightButton, pos=self.point(20, 40))
        self.assertEqual(self.view.clone_source, (20, 40))
        self.assertFalse(session.can_undo)
        self.click_image(88, 40)
        first_result = session.current.copy()

        QTest.mouseClick(viewport, Qt.MouseButton.RightButton, pos=self.point(62, 40))
        self.assertEqual(self.view.clone_source, (62, 40))
        self.assertEqual(len(session.history), 2)
        np.testing.assert_array_equal(session.current, first_result)

        QTest.mouseClick(viewport, Qt.MouseButton.RightButton, pos=self.point(-2, 40))
        self.assertEqual(self.view.clone_source, (62, 40))
        self.click_image(20, 40)
        np.testing.assert_array_equal(session.current[40, 20], (0, 0, 0, 255))
        np.testing.assert_array_equal(session.current[40, 88], (220, 100, 50, 255))
        self.assertEqual(len(session.history), 3)

    def test_drag_commits_once_and_flushes_the_final_point(self):
        self.click_image(20, 40)
        viewport = self.view.viewport()
        QTest.mousePress(viewport, Qt.MouseButton.LeftButton, pos=self.point(75, 40))
        self.assertFalse(self.dialog._session.can_undo)
        QTest.mouseMove(viewport, self.point(87, 40))
        QTest.mouseRelease(viewport, Qt.MouseButton.LeftButton, pos=self.point(100, 40))
        applied = self.dialog._session.current
        np.testing.assert_array_equal(applied[40, 75:101, 0], 220)
        self.assertEqual(len(self.dialog._session.history), 2)
        self.assertFalse(self.dialog._clone_preview_timer.isActive())
        self.assertEqual(self.view._pixmap_item.pixmap().toImage().pixelColor(100, 40).red(), 220)
