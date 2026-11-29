"""TEST-ONLY: checks for the optional restoration GUI."""
import unittest
try:
    import numpy as np
    from PySide6.QtGui import QImage
    from archivia.gui_restoration import array_to_image, FILTERS
except ImportError:
    np = None


@unittest.skipIf(np is None, "Optional GUI/restoration dependencies absent")
class RestorationGuiTests(unittest.TestCase):
    def test_rgb_pixel_order_and_copy(self):
        array = np.zeros((8, 9, 3), dtype=np.uint8)
        array[2, 3] = (200, 40, 10)
        image = array_to_image(array)
        array[:] = 0
        self.assertEqual((image.width(), image.height()), (9, 8))
        self.assertEqual(image.pixelColor(3, 2).getRgb()[:3], (200, 40, 10))

    def test_filter_parameters_match_motor(self):
        import inspect
        from archivia import restoration
        for function, parameters in FILTERS.values():
            signature = inspect.signature(getattr(restoration, function))
            for key, label, low, high, default, step in parameters:
                self.assertIn(key, signature.parameters)
                self.assertLessEqual(low, default)
                self.assertLessEqual(default, high)
                self.assertGreater(step, 0)
