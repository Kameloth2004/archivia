"""Regression coverage for local color selection."""
import unittest

try:
    import numpy as np
    import cv2
except ImportError:
    np = None

from archivia.restoration_color_select import select_color, merge_selection
from archivia.restoration_mask_history import MaskHistory


@unittest.skipIf(np is None,"Optional restoration dependencies unavailable")
class ColorSelectionTests(unittest.TestCase):
    def setUp(self):
        self.source = np.full((25,25,3),(180,100,90),dtype=np.uint8)
        self.source[10:13,10:13] = (20,15,10)
        self.source[10:12,16:18] = (20,15,10)
        self.source[13,12] = (30,15,10)

    def test_exact_connected(self):
        mask = select_color(self.source,11,11,tolerance=0,radius=12)
        self.assertEqual(int(mask.sum()),9)
        self.assertTrue(mask[10:13,10:13].all())
        self.assertFalse(mask[10,16])

    def test_disconnected(self):
        mask = select_color(self.source,11,11,tolerance=0,radius=12,connected=False)
        self.assertEqual(int(mask.sum()),13)

    def test_tolerance_and_fixed_seed(self):
        low = select_color(self.source,11,11,tolerance=0)
        high = select_color(self.source,11,11,tolerance=10)
        self.assertTrue((low <= high).all())
        self.assertEqual(int(high.sum()),10)

    def test_radius_and_edges(self):
        solid = np.zeros((25,25,3),dtype=np.uint8)
        mask = select_color(solid,12,12,tolerance=0,radius=2)
        self.assertEqual(int(mask.sum()),13)
        mask = select_color(solid,0,0,tolerance=0,radius=2)
        self.assertEqual(int(mask.sum()),6)

    def test_transparency_blocks_connectivity(self):
        rgba = np.zeros((5,7,4),dtype=np.uint8)
        rgba[:,:,3]=255
        rgba[:,3,3]=0
        mask=select_color(rgba,1,2,tolerance=0,radius=12)
        self.assertEqual(int(mask.sum()),15)
        self.assertFalse(mask[:,3:].any())
        with self.assertRaises(ValueError):
            select_color(rgba,3,2)

    def test_no_input_mutation_and_merge_history(self):
        before=self.source.copy()
        selection=select_color(self.source,11,11,tolerance=0)
        protected=np.zeros_like(selection)
        protected[11,11]=True
        history=MaskHistory()
        history.begin(None)
        result=merge_selection(None,selection,excluded=protected)
        history.finish(result)
        self.assertEqual(int(result.sum()),8)
        self.assertFalse(result[11,11])
        self.assertIsNone(history.undo(result))
        np.testing.assert_array_equal(history.redo(None),result)
        erased=merge_selection(result,selection,erase=True)
        self.assertFalse(erased.any())
        self.assertEqual(int(result.sum()),8)
        np.testing.assert_array_equal(self.source,before)

    def test_invalid_parameters(self):
        for kwargs in (dict(radius=0),dict(radius=513),dict(tolerance=-1),
                       dict(tolerance=256),dict(connected=1)):
            with self.subTest(kwargs=kwargs),self.assertRaises(ValueError):
                select_color(self.source,11,11,**kwargs)
        with self.assertRaises(ValueError):
            select_color(self.source,-1,0)
        with self.assertRaises(ValueError):
            merge_selection(np.zeros((2,2),dtype=bool),
                            np.zeros((3,3),dtype=bool))
