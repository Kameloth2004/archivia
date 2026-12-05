"""TEST-ONLY: restoration workspace controls."""
import os
import unittest
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
try:
    from PySide6.QtWidgets import QApplication, QSpinBox, QDoubleSpinBox
    from archivia.gui_restoration_layout import TOOL_GROUPS, ToolNavigator, slider_field
    from archivia.gui_restoration import FILTERS
except ImportError:
    QApplication = None


@unittest.skipIf(QApplication is None, "Optional Qt unavailable")
class LayoutTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def test_categories_cover_all_tools_once(self):
        names = [name for _,_,tools in TOOL_GROUPS for name in tools]
        self.assertEqual(len(names),len(set(names)))
        self.assertEqual(set(names),set(FILTERS)|{"Pincel de clonagem"})

    def test_navigation(self):
        tree = ToolNavigator()
        received = []
        tree.selected.connect(received.append)
        tree.select_tool("Curvas RGB")
        self.assertEqual(tree.currentItem().text(0),"Curvas RGB")
        self.assertEqual(received,[])
        tree.setCurrentItem(tree._items["Cores"])
        self.assertEqual(received,["Cores"])
        tree.close()

    def test_integer_slider(self):
        field = QSpinBox()
        field.setRange(1,99)
        field.setValue(20)
        wrapper,bar = slider_field("Pincel",field)
        bar.setValue(44)
        self.assertEqual(field.value(),44)
        field.setValue(11)
        self.assertEqual(bar.value(),11)
        wrapper.close()

    def test_decimal_slider(self):
        field = QDoubleSpinBox()
        field.setDecimals(2)
        field.setRange(-1,2)
        field.setSingleStep(.05)
        wrapper,bar = slider_field("Intensidade",field)
        bar.setValue(-35)
        self.assertAlmostEqual(field.value(),-.35)
        field.setValue(1.23)
        self.assertEqual(bar.value(),123)
        wrapper.close()
