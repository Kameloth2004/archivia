"""Geometry and Qt regression checks without model weights."""
import os
import unittest
from unittest.mock import patch
from types import SimpleNamespace

try:
    import numpy as np
except ImportError:
    np = None

from archivia.restoration_masks import edit_shape
from archivia.restoration_mask_history import MaskHistory


@unittest.skipIf(np is None, "NumPy unavailable")
class GeometryTests(unittest.TestCase):
    def test_rectangle_inclusive_reverse_and_clip(self):
        mask = np.zeros((12,15),dtype=bool)
        edit_shape(mask,(7,8),(3,4),shape="rectangle")
        expected = np.zeros_like(mask)
        expected[4:9,3:8] = True
        np.testing.assert_array_equal(mask,expected)
        edit_shape(mask,(-3,-2),(1,1),shape="rectangle")
        self.assertEqual(int(mask.sum()),29)

    def test_line_width_and_erase(self):
        mask = np.zeros((20,20),dtype=bool)
        edit_shape(mask,(2,3),(16,3),shape="line",width=3)
        self.assertTrue(mask[3,2:17].all())
        self.assertTrue(mask[2,4:15].all())
        self.assertFalse(mask[0].any())
        edit_shape(mask,(2,3),(16,3),shape="line",width=3,erase=True)
        self.assertFalse(mask.any())

    def test_ellipse_and_subtraction(self):
        mask = np.zeros((15,15),dtype=bool)
        edit_shape(mask,(2,2),(12,12),shape="ellipse")
        self.assertTrue(mask[7,7])
        self.assertFalse(mask[2,2])
        self.assertTrue(mask[7,2])
        edit_shape(mask,(6,6),(8,8),shape="rectangle",erase=True)
        self.assertFalse(mask[6:9,6:9].any())
        self.assertFalse(mask[0].any())

    def test_history_one_operation_and_independent_protection(self):
        damage = np.zeros((20,20),dtype=bool)
        protection = np.zeros_like(damage)
        history = MaskHistory()
        history.begin(damage)
        edit_shape(damage,(2,2),(10,10),shape="rectangle")
        history.finish(damage)
        edit_shape(protection,(5,5),(7,7),shape="ellipse")
        before = protection.copy()
        self.assertIsNone(history.undo(damage))
        self.assertFalse(history.can_undo)
        restored = history.redo(None)
        np.testing.assert_array_equal(restored,damage)
        np.testing.assert_array_equal(protection,before)

    def test_invalid_shape_and_coordinates(self):
        mask = np.zeros((10,10),dtype=bool)
        for shape,start in (("unknown",(0,0)),("line",(float("nan"),0))):
            with self.assertRaises(ValueError):
                edit_shape(mask,start,(2,2),shape=shape)


try:
    os.environ.setdefault("QT_QPA_PLATFORM","offscreen")
    from PySide6.QtWidgets import QApplication, QSpinBox, QDoubleSpinBox, QDialog, QComboBox, QStackedWidget
    from PySide6.QtCore import Qt
    from archivia.gui_restoration_layout import slider_field
    from archivia.gui_restoration import RestorationDialog
except ImportError:
    QApplication = None


@unittest.skipIf(QApplication is None, "Qt restoration dependencies unavailable")
class QtControlsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def test_numeric_values_and_slider_sync(self):
        for field in (QSpinBox(),QDoubleSpinBox()):
            field.setRange(0,99)
            field.setValue(23)
            container,slider = slider_field("Diâmetro",field)
            container.show()
            self.app.processEvents()
            self.assertTrue(field.lineEdit().isVisible())
            self.assertTrue(field.lineEdit().text().startswith("23"))
            self.assertGreater(field.lineEdit().width(),0)
            scale = 100 if isinstance(field,QDoubleSpinBox) else 1
            slider.setValue(40*scale)
            self.assertEqual(field.value(),40)
            field.setValue(17)
            self.assertEqual(slider.value(),17*scale)
            container.close()

    def test_only_selected_ai_panel_is_visible(self):
        from pathlib import Path
        from archivia.restoration_ai_preferences import ModelPreference
        # Test the real dialog construction without loading a photo or AI weights.
        parent = QDialog()
        owner = SimpleNamespace(_worker=None,_clone_stroke=None,_session=None,
                                _mask=None,_selected_ai_model="lama")
        def fake_exec(dialog):
            selector = next(box for box in dialog.findChildren(QComboBox)
                            if box.accessibleName()=="Modelo de IA local")
            stack = dialog.findChild(QStackedWidget)
            self.assertEqual(selector.currentData(),"lama")
            self.assertEqual(stack.currentIndex(),1)
            self.assertTrue(stack.widget(0).isHidden())
            selector.setCurrentIndex(0)
            self.assertEqual(stack.currentIndex(),0)
            self.assertTrue(stack.widget(1).isHidden())
            return QDialog.DialogCode.Rejected
        # The actual method requires a QWidget parent; use a real lightweight
        # dialog with only the attributes read before inference.
        for key,value in vars(owner).items():
            setattr(parent,key,value)
        with patch("archivia.gui_restoration.load_preference",return_value=ModelPreference()), patch.object(QDialog,"exec",fake_exec):
            RestorationDialog._open_ai_overview(parent)
        parent.close()
