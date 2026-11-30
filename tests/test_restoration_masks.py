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


    def test_reference_overlay_colors(self):
        from archivia.restoration_masks import reference_overlay
        mask = np.zeros((10,10), dtype=bool)
        reference = mask.copy()
        mask[1,1] = True
        reference[2,2] = True
        overlay = reference_overlay(mask, reference)
        np.testing.assert_array_equal(overlay[1,1], [255,65,40,150])
        np.testing.assert_array_equal(overlay[2,2], [0,210,230,150])
        self.assertFalse(overlay[0,0].any())

    def test_reference_selection_excludes_transparent_pixels(self):
        from archivia.restoration_masks import prepare_reference_masks
        source = np.full((30,30,4),255,dtype=np.uint8)
        mask = np.zeros((30,30),dtype=bool)
        ref = mask.copy()
        mask[5:10,5:10] = True
        ref[15:20,15:20] = True
        source[5,5,3] = source[15,15,3] = 0
        result = prepare_reference_masks(source,mask,ref,localized=True)
        self.assertEqual(result["mask"].sum(),24)
        self.assertEqual(result["reference_mask"].sum(),24)
        self.assertEqual(mask.sum(),25)
        self.assertEqual(ref.sum(),25)

    def test_reference_selection_validation(self):
        from archivia.restoration_masks import prepare_reference_masks
        source = np.zeros((30,30,3),dtype=np.uint8)
        ref = np.zeros((30,30),dtype=bool)
        ref[5:10,5:10] = True
        with self.assertRaises(ValueError):
            prepare_reference_masks(source,ref,ref,localized=True)
        with self.assertRaises(ValueError):
            prepare_reference_masks(source,None,None,localized=False)
        with self.assertRaises(ValueError):
            prepare_reference_masks(source,None,np.zeros_like(ref),localized=False)
        with self.assertRaises(ValueError):
            prepare_reference_masks(source,~ref,ref,localized=True)
        result = prepare_reference_masks(source,None,ref,localized=False)
        self.assertEqual(set(result),{"reference_mask"})
        np.testing.assert_array_equal(result["reference_mask"],ref)


    def test_continuous_stroke_and_erase(self):
        from archivia.restoration_masks import edit_stroke
        mask = np.zeros((40,60), dtype=bool)
        edit_stroke(mask, (5,20), (50,20), width=5)
        self.assertTrue(mask[20,5:51].all())
        self.assertFalse(mask[0].any())
        edit_stroke(mask, (5,20), (50,20), width=5, erase=True)
        self.assertFalse(mask.any())

    def test_diagonal_single_pixel_stroke(self):
        from archivia.restoration_masks import edit_stroke
        mask = np.zeros((40,40), dtype=bool)
        edit_stroke(mask, (2,2), (30,30), width=1)
        self.assertTrue(mask.diagonal()[2:31].all())
        self.assertEqual(mask.sum(),29)

    def test_protected_pixels_exact_rgb_and_rgba(self):
        from archivia.restoration_masks import preserve_protected
        for channels in (3,4):
            source = np.full((20,20,channels),100,dtype=np.uint8)
            result = np.full_like(source,200)
            protected = np.zeros((20,20),dtype=bool)
            protected[5:10,5:10] = True
            output = preserve_protected(source,result,protected)
            np.testing.assert_array_equal(output[protected],source[protected])
            np.testing.assert_array_equal(output[~protected],result[~protected])
            self.assertTrue((result==200).all())

    def test_protection_overlay_priority(self):
        from archivia.restoration_masks import reference_overlay
        mask = np.zeros((10,10),dtype=bool)
        mask[2,2] = True
        overlay = reference_overlay(mask,None,mask)
        np.testing.assert_array_equal(overlay[2,2],[70,200,75,140])
        self.assertFalse(overlay[0,0].any())
