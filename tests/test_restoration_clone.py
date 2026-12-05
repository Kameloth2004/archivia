"""Synthetic clone brush tests."""
import unittest
try:
    import numpy as np
except ImportError:
    np = None
from archivia.restoration_clone import CloneStroke, clone_stroke


@unittest.skipIf(np is None,"Optional NumPy unavailable")
class CloneTests(unittest.TestCase):
    def setUp(self):
        self.image = np.zeros((40,60,3),dtype=np.uint8)
        self.image[:,:30] = (180,100,60)

    def test_exact_copy_and_original(self):
        original = self.image.copy()
        result = clone_stroke(self.image,source_point=(10,20),points=[(40,20)],width=5,hardness=1)
        np.testing.assert_array_equal(result[20,40],[180,100,60])
        np.testing.assert_array_equal(result[0,40],[0,0,0])
        np.testing.assert_array_equal(self.image,original)

    def test_opacity_not_accumulated_within_stroke(self):
        result = clone_stroke(self.image,source_point=(10,20),points=[(40,20)]*10,width=5,opacity=.5,hardness=1)
        np.testing.assert_array_equal(result[20,40],[90,50,30])

    def test_continuous_aligned_sampling(self):
        result = clone_stroke(self.image,source_point=(5,20),points=[(35,20),(55,20)],width=3,hardness=1)
        self.assertTrue((result[20,35:56,0]==180).all())

    def test_protection_and_alpha(self):
        rgba = np.dstack((self.image,np.full((40,60),255,dtype=np.uint8)))
        rgba[20,10,3] = 0
        protection = np.zeros((40,60),dtype=bool)
        protection[21,40] = True
        result = clone_stroke(rgba,source_point=(10,20),points=[(40,20)],width=7,hardness=1,protected_mask=protection)
        np.testing.assert_array_equal(result[20,40],rgba[20,40])
        np.testing.assert_array_equal(result[21,40],rgba[21,40])
        np.testing.assert_array_equal(result[:,:,3],rgba[:,:,3])
        self.assertEqual(result[19,40,0],180)

    def test_source_boundary_clipped(self):
        result = clone_stroke(self.image,source_point=(0,0),points=[(40,20)],width=9,hardness=1)
        self.assertEqual(result[20,40,0],180)
        self.assertEqual(result[19,40,0],0)

    def test_soft_edges(self):
        result = clone_stroke(self.image,source_point=(10,20),points=[(40,20)],width=9,hardness=0)
        self.assertEqual(result[20,40,0],180)
        self.assertGreater(result[20,44,0],0)
        self.assertLess(result[20,44,0],180)

    def test_invalid_parameters(self):
        for params in ({"width":0},{"opacity":2},{"hardness":-1}):
            with self.assertRaises(ValueError):
                CloneStroke(self.image,(10,20),(40,20),**params)
        with self.assertRaises(ValueError):
            clone_stroke(self.image,source_point=(10,20),points=[])
