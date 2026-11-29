"""TEST-ONLY: synthetic band damage, no personal images."""
import unittest
try:
    import numpy as np
except ImportError:
    np = None
from archivia.restoration import reduce_residual_bands, interpolate_horizontal_damage


@unittest.skipIf(np is None, "Optional NumPy unavailable")
class ResidualBandTests(unittest.TestCase):
    def test_irregular_bands_on_gradient(self):
        clean = np.tile(np.arange(64, dtype=np.uint8) + 80, (96, 1))
        dirty = clean.copy()
        dirty[12] += 22
        dirty[35:37] -= 18
        dirty[71] += 12
        original = dirty.copy()
        result = reduce_residual_bands(dirty, strength=1)
        np.testing.assert_array_equal(result, clean)
        np.testing.assert_array_equal(dirty, original)

    def test_rgb_protection_and_shift_limit(self):
        image = np.full((64,64,3), 100, dtype=np.uint8)
        image[20] = (150,130,80)
        protected = np.zeros(image.shape[:2], dtype=bool)
        protected[20,10:20] = True
        result = reduce_residual_bands(image, strength=1, max_shift=20, protected_mask=protected)
        np.testing.assert_array_equal(result[20,0], [130,110,100])
        np.testing.assert_array_equal(result[protected], image[protected])

    def test_neutral_and_smooth_gradient(self):
        image = np.tile(np.arange(64, dtype=np.uint8)[:,None], (1,64))
        np.testing.assert_array_equal(reduce_residual_bands(image), image)
        result = reduce_residual_bands(image, strength=0)
        np.testing.assert_array_equal(result, image)
        self.assertFalse(np.shares_memory(result, image))

    def test_invalid_parameters(self):
        image = np.zeros((32,32), dtype=np.uint8)
        for kwargs in ({"radius":0}, {"strength":2}, {"threshold":-1}, {"max_shift":0}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                reduce_residual_bands(image, **kwargs)


@unittest.skipIf(np is None, "Optional NumPy unavailable")
class InterpolationTests(unittest.TestCase):
    def test_exact_linear_gradient_recovery(self):
        clean = np.repeat(np.tile(np.arange(64,dtype=np.uint8)[:,None]+50,(1,64))[:,:,None],3,axis=2)
        mask = np.zeros(clean.shape[:2], dtype=bool)
        mask[20:22,5:50] = True
        dirty = clean.copy()
        dirty[mask] = 240
        original = dirty.copy()
        result = interpolate_horizontal_damage(dirty, mask)
        np.testing.assert_array_equal(result, clean)
        np.testing.assert_array_equal(dirty, original)

    def test_skips_edges_wide_and_protected_runs(self):
        image = np.full((64,64),100,dtype=np.uint8)
        mask = np.zeros(image.shape,dtype=bool)
        mask[:2,5] = True
        mask[10:16,6] = True
        mask[20:22,7:9] = True
        image[mask] = 250
        protected = np.zeros_like(mask)
        protected[20,7] = True
        result = interpolate_horizontal_damage(image, mask, protected_mask=protected)
        np.testing.assert_array_equal(result[:2,5], image[:2,5])
        np.testing.assert_array_equal(result[10:16,6], image[10:16,6])
        np.testing.assert_array_equal(result[20:22,7], image[20:22,7])
        np.testing.assert_array_equal(result[20:22,8], [100,100])
        np.testing.assert_array_equal(result[~mask], image[~mask])

    def test_strength_and_invalid_masks(self):
        image = np.full((64,64),100,dtype=np.uint8)
        mask = np.zeros(image.shape,dtype=bool)
        mask[20,20] = True
        image[mask] = 200
        self.assertEqual(interpolate_horizontal_damage(image,mask,strength=.5)[20,20],150)
        with self.assertRaises(ValueError):
            interpolate_horizontal_damage(image,~mask)
        with self.assertRaises(ValueError):
            interpolate_horizontal_damage(image,mask.astype(np.uint8))
