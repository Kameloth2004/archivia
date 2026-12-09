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


    def test_new_filters_identity_and_api(self):
        from archivia import restoration
        image = np.full((32,40,3),110,dtype=np.uint8)
        for name in ("local_contrast","selective_blur","correct_uneven_lighting"):
            function = getattr(restoration,name)
            np.testing.assert_array_equal(function(image,strength=0),image)
            np.testing.assert_array_equal(function(image),image)

    def test_blur_softens_edge_and_respects_mask(self):
        from archivia.restoration import selective_blur
        image = np.zeros((40,40,3),dtype=np.uint8)
        image[:,20:] = 200
        mask = np.zeros((40,40),dtype=bool)
        mask[10:30,15:25] = True
        protection = np.zeros_like(mask)
        protection[10:15] = True
        result = selective_blur(image,strength=1,radius=2,mask=mask,protected_mask=protection)
        np.testing.assert_array_equal(result[~(mask & ~protection)],image[~(mask & ~protection)])
        self.assertGreater(result[20,19,0],0)
        self.assertLess(result[20,20,0],200)

    def test_clahe_selected_nonuniform_region(self):
        from archivia.restoration import local_contrast
        image = np.tile(np.arange(80,112,dtype=np.uint8),(32,1))[:,:,None].repeat(3,axis=2)
        mask = np.zeros((32,32),dtype=bool)
        mask[4:28,4:28] = True
        result = local_contrast(image,strength=1,tiles=4,mask=mask)
        np.testing.assert_array_equal(result[~mask],image[~mask])
        self.assertTrue((result[mask]!=image[mask]).any())

    def test_lighting_reduces_gradient_with_bounded_shift(self):
        from archivia.restoration import correct_uneven_lighting
        image = np.tile(np.linspace(70,170,120).astype(np.uint8),(80,1))[:,:,None].repeat(3,axis=2)
        result = correct_uneven_lighting(image,strength=1,scale=15,max_shift=30)
        self.assertLess(float(result.std()),float(image.std()))
        self.assertLessEqual(np.abs(result.astype(int)-image.astype(int)).max(),30)

    def test_new_filters_protection_and_invalid_controls(self):
        from archivia.restoration import local_contrast, selective_blur, correct_uneven_lighting
        image = np.tile(np.arange(32,dtype=np.uint8),(32,1))[:,:,None].repeat(3,axis=2)
        protected = np.ones((32,32),dtype=bool)
        for function in (local_contrast,selective_blur,correct_uneven_lighting):
            np.testing.assert_array_equal(function(image,protected_mask=protected),image)
            with self.assertRaises(ValueError):
                function(image,strength=2)
        with self.assertRaises(ValueError):
            local_contrast(image,tiles=0)
        with self.assertRaises(ValueError):
            selective_blur(image,radius=0)
        with self.assertRaises(ValueError):
            correct_uneven_lighting(image,scale=0)


    def test_grain_reduces_noise(self):
        from archivia.restoration import reduce_grain
        rng = np.random.default_rng(42)
        gray = np.clip(120+rng.integers(-10,11,(64,64)),0,255).astype(np.uint8)
        image = gray[:,:,None].repeat(3,axis=2)
        result = reduce_grain(image,strength=1,sensitivity=20)
        self.assertLess(result.std(),image.std())

    def test_deblur_increases_edge_contrast(self):
        from archivia.restoration import correct_blur
        sharp = np.full((64,64,3),60,dtype=np.uint8)
        sharp[:,32:] = 180
        image = cv2.GaussianBlur(sharp,(0,0),1.2)
        result = correct_blur(image,strength=1,radius=1.2,iterations=8)
        self.assertGreater(int(result[32,32,0])-int(result[32,31,0]),
                           int(image[32,32,0])-int(image[32,31,0]))
        self.assertLessEqual(np.abs(result.astype(int)-image.astype(int)).max(),25)

    def test_monochrome_weights(self):
        from archivia.restoration import convert_monochrome
        image = np.array([[[200,100,50],[20,40,60]]],dtype=np.uint8)
        result = convert_monochrome(image,red=100,green=0,blue=0)
        np.testing.assert_array_equal(result,[[[200,200,200],[20,20,20]]])
        partial = convert_monochrome(image,strength=.5,red=100,green=0,blue=0)
        np.testing.assert_array_equal(partial[0,0],[200,150,125])

    def test_final_filters_identity_and_selection(self):
        from archivia.restoration import reduce_grain, correct_blur, convert_monochrome
        rng = np.random.default_rng(7)
        image = rng.integers(30,220,(32,32,3),dtype=np.uint8)
        original = image.copy()
        mask = np.zeros((32,32),dtype=bool)
        mask[4:24,4:24] = True
        protected = np.zeros_like(mask)
        protected[4:8] = True
        for function in (reduce_grain,correct_blur,convert_monochrome):
            np.testing.assert_array_equal(function(image,strength=0),image)
            result = function(image,mask=mask,protected_mask=protected)
            np.testing.assert_array_equal(result[~(mask & ~protected)],image[~(mask & ~protected)])
            np.testing.assert_array_equal(image,original)

    def test_final_filters_invalid_controls(self):
        from archivia.restoration import reduce_grain, correct_blur, convert_monochrome
        image = np.zeros((8,8,3),dtype=np.uint8)
        for function, params in ((reduce_grain,{"radius":0}),(correct_blur,{"iterations":13}),
                                 (convert_monochrome,{"red":0,"green":0,"blue":0})):
            with self.assertRaises(ValueError):
                function(image,**params)
