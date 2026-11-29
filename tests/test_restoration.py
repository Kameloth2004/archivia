"""TEST-ONLY: synthetic images, no personal media or file writes."""
import unittest

try:
    import numpy as np
except ImportError:
    np = None

from archivia.restoration import reduce_horizontal_bands


@unittest.skipIf(np is None, "Optional restoration dependency not installed")
class RestorationTests(unittest.TestCase):
    def test_known_bands(self):
        y = np.arange(96)
        clean = np.tile(np.linspace(70, 170, 64), (96, 1))
        dirty = np.rint(clean + 18 * np.sin(2 * np.pi * y[:, None] / 12)).astype(np.uint8)
        original = dirty.copy()
        result = reduce_horizontal_bands(dirty, period=12, strength=1)
        self.assertLess(np.mean(abs(result.astype(float) - clean)), 1)
        np.testing.assert_array_equal(dirty, original)
        self.assertEqual(result.shape, dirty.shape)
        self.assertEqual(result.dtype, dirty.dtype)

    def test_rgb_and_zero_strength(self):
        image = np.full((96, 64, 3), 120, dtype=np.uint8)
        result = reduce_horizontal_bands(image, period=12)
        np.testing.assert_array_equal(result, image)
        zero = reduce_horizontal_bands(image, period=12, strength=0)
        np.testing.assert_array_equal(zero, image)
        self.assertFalse(np.shares_memory(zero, image))

    def test_invalid_parameters(self):
        image = np.zeros((96, 64), dtype=np.uint8)
        for kwargs in ({"period": 2}, {"period": 40}, {"period": 12, "strength": 2},
                       {"period": 12, "harmonics": 0}, {"period": 12, "bandwidth": 0}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                reduce_horizontal_bands(image, **kwargs)
        with self.assertRaises(ValueError):
            reduce_horizontal_bands(image.astype(float), period=12)
