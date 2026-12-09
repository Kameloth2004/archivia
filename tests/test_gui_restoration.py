"""TEST-ONLY: checks for the optional restoration GUI."""
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
try:
    import numpy as np
    from PySide6.QtGui import QImage
    from archivia.gui_restoration import array_to_image, FILTERS, load_restoration_image, apply_preview_filter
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


    def test_rgba_pixel_order_and_copy(self):
        array = np.zeros((8, 9, 4), dtype=np.uint8)
        array[2, 3] = (200, 40, 10, 128)
        image = array_to_image(array)
        array[:] = 0
        self.assertTrue(image.hasAlphaChannel())
        self.assertEqual(image.pixelColor(3, 2).getRgb(), (200, 40, 10, 128))

    def test_load_png_with_alpha(self):
        array = np.full((8, 9, 4), 255, dtype=np.uint8)
        array[2, 3] = (200, 40, 10, 128)
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / "fixture.png"
            self.assertTrue(array_to_image(array).save(str(path), "PNG"))
            info = path.stat()
            original = path.read_bytes()
            result = load_restoration_image(root, path, (info.st_size, info.st_mtime_ns))
            np.testing.assert_array_equal(result, array)
            self.assertEqual(path.read_bytes(), original)

    def test_filter_preserves_alpha_and_invisible_pixels(self):
        source = np.full((8, 9, 4), 100, dtype=np.uint8)
        source[0, 0, 3] = 0
        source[0, 1, 3] = 255
        original = source.copy()

        def mock_filter(rgb, *, value):
            self.assertEqual(rgb.shape, (8, 9, 3))
            return np.full_like(rgb, value)

        result = apply_preview_filter(source, mock_filter, {"value": 180})
        np.testing.assert_array_equal(result[:, :, 3], original[:, :, 3])
        np.testing.assert_array_equal(result[0, 0], original[0, 0])
        np.testing.assert_array_equal(result[0, 1, :3], [180, 180, 180])
        np.testing.assert_array_equal(source, original)
