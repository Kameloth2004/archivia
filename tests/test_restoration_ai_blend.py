"""Synthetic tests of the CPU-only neural blend."""
import unittest

try:
    import numpy as np
except ImportError:
    np = None

from archivia.restoration_ai_blend import blend_ai_result


@unittest.skipIf(np is None, "Optional NumPy unavailable")
class BlendTests(unittest.TestCase):
    def setUp(self):
        self.source = np.full((3,4,3), 20, dtype=np.uint8)
        self.neural = np.full_like(self.source, 220)

    def test_endpoints_and_midpoint(self):
        for intensity, expected in ((0,20),(25,70),(50,120),(75,170),(100,220)):
            with self.subTest(intensity=intensity):
                result = blend_ai_result(self.source,self.neural,intensity)
                self.assertTrue(np.all(result == expected))
                self.assertFalse(np.shares_memory(result,self.source))

    def test_not_cumulative(self):
        blend_ai_result(self.source,self.neural,25)
        blend_ai_result(self.source,self.neural,100)
        result = blend_ai_result(self.source,self.neural,25)
        self.assertTrue(np.all(result == 70))
        self.assertTrue(np.all(self.source == 20))
        self.assertTrue(np.all(self.neural == 220))

    def test_rgba_and_invisible_pixels(self):
        source = np.full((2,2,4),20,dtype=np.uint8)
        source[:,:,3] = [[0,50],[128,255]]
        neural = np.full_like(source,220)
        result = blend_ai_result(source,neural,50)
        np.testing.assert_array_equal(result[:,:,3],source[:,:,3])
        np.testing.assert_array_equal(result[0,0],source[0,0])
        self.assertTrue(np.all(result[1,1,:3]==120))

    def test_protection(self):
        protection = np.zeros(self.source.shape[:2],dtype=bool)
        protection[0,0] = True
        for intensity in (0,25,50,100):
            result = blend_ai_result(self.source,self.neural,intensity,protection)
            np.testing.assert_array_equal(result[protection],self.source[protection])
            self.assertTrue(np.all(result[~protection] == 20+2*intensity))

    def test_invalid_arguments(self):
        for intensity in (-1,101,True,3.5):
            with self.assertRaises(ValueError):
                blend_ai_result(self.source,self.neural,intensity)
        with self.assertRaises(ValueError):
            blend_ai_result(self.source,self.neural[:1],50)
        with self.assertRaises(ValueError):
            blend_ai_result(self.source.astype(float),self.neural,50)
        with self.assertRaises(ValueError):
            blend_ai_result(self.source,self.neural,50,np.zeros((1,1),dtype=bool))

    def test_rounding_and_extremes(self):
        source = np.array([[[0,255,255]]],dtype=np.uint8)
        neural = np.array([[[255,0,255]]],dtype=np.uint8)
        np.testing.assert_array_equal(blend_ai_result(source,neural,50),
                                      np.array([[[128,128,255]]],dtype=np.uint8))
