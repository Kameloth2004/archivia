"""TEST-ONLY: mask editing with synthetic arrays."""
import unittest
try:
    import numpy as np
except ImportError:
    np = None
from archivia.restoration_masks import edit_mask, mask_overlay, brush_bounds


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

    def test_circular_brush_excludes_corners(self):
        mask = np.zeros((30,30), dtype=bool)
        edit_mask(mask, 15, 15, width=5)
        self.assertEqual(mask.sum(), 21)
        self.assertFalse(mask[13,13])
        self.assertTrue(mask[15,13])
        self.assertTrue(mask[15,15])
        edit_mask(mask, 15, 15, width=5, erase=True)
        self.assertFalse(mask.any())

    def test_cursor_bounds_match_even_brush(self):
        mask = np.zeros((40,40), dtype=bool)
        x,y,w,h = brush_bounds(20.4, 19.8, 20)
        self.assertEqual((x,y,w,h), (10,9,20,20))
        edit_mask(mask,20.4,19.8,width=20)
        yy,xx = np.nonzero(mask)
        self.assertEqual((xx.min(),yy.min(),xx.max(),yy.max()),(10,9,29,28))
        self.assertFalse(mask[y,x])
        self.assertTrue(mask[19,20])
