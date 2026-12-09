"""TEST-ONLY: diagnostic calculations using synthetic data."""
import unittest
try:
    import numpy as np
except ImportError:
    np = None
from archivia.restoration_diagnostics import measured_period, preview_difference


class PeriodTests(unittest.TestCase):
    def test_count_includes_endpoints(self):
        self.assertAlmostEqual(measured_period(100, 217.2, 11), 11.72)
        self.assertAlmostEqual(measured_period(217.2, 100, 11), 11.72)

    def test_invalid_measurements(self):
        for args in ((0, 10, 1), (0, 0, 2), (0, 2, 2), (float("nan"), 10, 2)):
            with self.subTest(args=args), self.assertRaises(ValueError):
                measured_period(*args)


@unittest.skipIf(np is None, "Optional NumPy unavailable")
class DifferenceTests(unittest.TestCase):
    def test_rgb_change(self):
        a = np.zeros((8, 8, 3), dtype=np.uint8)
        b = a.copy()
        b[0, 0] = (30, 60, 90)
        result = preview_difference(a, b)
        self.assertAlmostEqual(result["changed_percent"], 100/64)
        self.assertAlmostEqual(result["mean"], 180/192)
        self.assertEqual(result["maximum"], 90)

    def test_rgba_ignores_hidden_pixels(self):
        a = np.zeros((8, 8, 4), dtype=np.uint8)
        a[0, 0, 3] = 255
        b = a.copy()
        b[0, 1, :3] = 255
        self.assertEqual(preview_difference(a, b), {"changed_percent": 0, "mean": 0, "maximum": 0})
        b[0, 0, :3] = 15
        self.assertEqual(preview_difference(a, b), {"changed_percent": 100, "mean": 15, "maximum": 15})

    def test_zero_and_invalid_shape(self):
        a = np.zeros((8, 8, 3), dtype=np.uint8)
        self.assertEqual(preview_difference(a, a), {"changed_percent": 0, "mean": 0, "maximum": 0})
        with self.assertRaises(ValueError):
            preview_difference(a, a[:4])
