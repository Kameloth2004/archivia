"""Synthetic array tests for tonal and detail filters."""
import unittest
try:
    import numpy as np
    import cv2
except ImportError:
    np = None
from archivia.restoration_detail import image_histograms, adjust_levels, adjust_curves, curve_lut, sharpen_detail


@unittest.skipIf(np is None, "Optional restoration dependencies absent")
class DetailTests(unittest.TestCase):
    def test_histogram_channels_and_alpha(self):
        image = np.array([[[255,0,0,255],[0,255,0,0],[0,0,255,128]]],dtype=np.uint8)
        hist = image_histograms(image)
        self.assertEqual(hist["R"][255],1)
        self.assertEqual(hist["G"][255],0)
        self.assertEqual(hist["B"][255],1)
        self.assertEqual(hist["Y"][76],1)
        self.assertEqual(hist["Y"][29],1)
        for counts in hist.values():
            self.assertEqual(counts.sum(),2)

    def test_identity(self):
        image = np.arange(256,dtype=np.uint8).reshape(16,16,1).repeat(3,axis=2)
        np.testing.assert_array_equal(adjust_levels(image),image)
        np.testing.assert_array_equal(adjust_curves(image),image)
        np.testing.assert_array_equal(sharpen_detail(image,amount=0),image)

    def test_levels_channel_and_endpoints(self):
        image = np.array([[[50,50,50],[200,200,200]]],dtype=np.uint8)
        result = adjust_levels(image,black=50,white=200,channel=1)
        np.testing.assert_array_equal(result,[[[0,50,50],[255,200,200]]])

    def test_levels_gamma_and_output(self):
        image = np.full((2,2,3),128,dtype=np.uint8)
        self.assertGreater(adjust_levels(image,gamma=2)[0,0,0],128)
        result = adjust_levels(np.array([[[0,255,128]]],dtype=np.uint8),output_black=20,output_white=230)
        self.assertEqual(result[0,0,0],20)
        self.assertEqual(result[0,0,1],230)

    def test_curve_knots_and_channel(self):
        lut = curve_lut(shadows=40,highlights=220)
        self.assertEqual(lut[64],40)
        self.assertEqual(lut[192],220)
        self.assertTrue((np.diff(lut.astype(int))>=0).all())
        image = np.full((2,2,3),64,dtype=np.uint8)
        np.testing.assert_array_equal(adjust_curves(image,shadows=40,channel=3)[0,0],[64,64,40])

    def test_invalid_controls(self):
        image = np.zeros((4,4,3),dtype=np.uint8)
        with self.assertRaises(ValueError):
            adjust_levels(image,black=200,white=100)
        with self.assertRaises(ValueError):
            adjust_curves(image,shadows=200,midtones=100)
        with self.assertRaises(ValueError):
            adjust_levels(image,channel=4)
        with self.assertRaises(ValueError):
            sharpen_detail(image,radius=0)

    def test_sharpen_selection_and_protection(self):
        image = np.full((32,32,3),80,dtype=np.uint8)
        image[:,16:] = 160
        mask = np.zeros((32,32),dtype=bool)
        mask[8:24,12:20] = True
        protection = np.zeros_like(mask)
        protection[8:12] = True
        result = sharpen_detail(image,amount=1,radius=1,threshold=0,mask=mask,protected_mask=protection)
        effective = mask & ~protection
        np.testing.assert_array_equal(result[~effective],image[~effective])
        self.assertTrue((result[effective]!=image[effective]).any())
        self.assertLess(result[16,15,0],80)
        self.assertGreater(result[16,16,0],160)
