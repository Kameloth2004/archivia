"""TEST-ONLY: mask editing with synthetic arrays."""
import unittest
try:
    import numpy as np
except ImportError:
    np = None
from archivia.restoration_masks import edit_mask, mask_overlay


@unittest.skipIf(np is None, "Optional NumPy unavailable")
class MaskTests(unittest.TestCase):
    def test_brush_and_erase(self):
        mask = np.zeros((20,30), dtype=bool)
        edit_mask(mask, 10, 10, width=3)
        self.assertEqual(mask.sum(), 9)
        edit_mask(mask, 10, 10, width=1, erase=True)
        self.assertEqual(mask.sum(), 8)

    def test_horizontal_line(self):
        mask = np.zeros((20,30), dtype=bool)
        edit_mask(mask, 10, 10, width=2, horizontal=True)
        self.assertEqual(mask.sum(), 60)
        edit_mask(mask, 10, 10, width=2, horizontal=True, erase=True)
        self.assertFalse(mask.any())

    def test_bounds(self):
        mask = np.zeros((20,30), dtype=bool)
        edit_mask(mask, 0, 0, width=3)
        self.assertEqual(mask.sum(), 4)
        edit_mask(mask, -1, 0, width=3)
        self.assertEqual(mask.sum(), 4)
        with self.assertRaises(ValueError):
            edit_mask(mask, 1, 1, width=0)

    def test_overlay(self):
        mask = np.zeros((8,9), dtype=bool)
        mask[2,3] = True
        rgba = mask_overlay(mask)
        self.assertEqual(rgba.shape, (8,9,4))
        np.testing.assert_array_equal(rgba[2,3], [255,65,40,150])
        self.assertFalse(rgba[~mask].any())
