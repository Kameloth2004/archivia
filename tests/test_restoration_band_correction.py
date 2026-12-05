"""Synthetic tests for the reviewed periodic correction motor."""
import unittest

from archivia.restoration_band_correction import correct_horizontal_bands
from archivia.restoration_band_diagnostics import diagnose_horizontal_bands

try:
    import numpy as np
except ImportError:
    np = None


@unittest.skipIf(np is None, "Optional NumPy unavailable")
class BandCorrectionTests(unittest.TestCase):
    def setUp(self):
        self.y = np.arange(360)[:,None]
        self.x = np.arange(192)[None,:]
        self.clean = np.rint(85+.08*self.y+.15*self.x).astype(np.uint8)

    def dirty(self, artifact):
        return np.clip(np.rint(self.clean.astype(float)+artifact),0,255).astype(np.uint8)

    def wave(self, period=23.7):
        return np.sin(2*np.pi*self.y/period)

    def correction(self, image, **options):
        diagnosis = diagnose_horizontal_bands(
            image, excluded_mask=options.get("protected_mask"))
        self.assertTrue(diagnosis["candidates"])
        period = diagnosis["candidates"][0]["period"]
        return correct_horizontal_bands(image,period=period,**options)

    def error(self, image):
        return float(np.mean(np.abs(image.astype(float)-self.clean)))

    def test_variable_amplitude_and_immutable_input(self):
        image = self.dirty((3+15*self.x/192)*self.wave())
        original = image.copy()
        result, report = self.correction(image,strength=1)
        self.assertLess(self.error(result), .15*self.error(image))
        self.assertEqual(result.dtype,image.dtype)
        self.assertEqual(result.shape,image.shape)
        self.assertGreater(report["changed_pixels"],0)
        np.testing.assert_array_equal(image,original)

    def test_narrow_bands_both_polarities(self):
        for width in (2,6):
            for polarity in (1,-1):
                with self.subTest(width=width,polarity=polarity):
                    image = self.dirty(polarity*24*(self.y%24<width))
                    result, report = self.correction(image,strength=1)
                    self.assertLess(self.error(result),.6*self.error(image))
                    self.assertEqual(report["profile_polarity"],
                                     "bright" if polarity>0 else "dark")

    def test_unsupported_strips_unchanged(self):
        image = self.dirty(12*self.wave()*(self.x>=48))
        result,report = self.correction(image,strength=1)
        np.testing.assert_array_equal(result[:,:48],image[:,:48])
        self.assertLess(report["support_fraction"],1)
        self.assertGreater(report["changed_pixels"],0)

    def test_zero_strength_and_shift_limit(self):
        image = self.dirty(18*self.wave())
        zero,report = self.correction(image,strength=0)
        np.testing.assert_array_equal(zero,image)
        self.assertFalse(np.shares_memory(zero,image))
        self.assertEqual(report["changed_pixels"],0)
        result, report = self.correction(image,strength=1,max_shift=4)
        self.assertLessEqual(np.abs(result.astype(int)-image).max(),4)
        self.assertEqual(report["max_applied_shift"],4)

    def test_rgb_shared_offset_and_channel_headroom(self):
        gray = self.dirty(18*self.wave())
        rgb = np.stack((gray,gray-30,gray+20),axis=2)
        rgb[30:34,70:74] = (1,100,254)
        result,report = self.correction(rgb,strength=1)
        delta = result.astype(int)-rgb.astype(int)
        np.testing.assert_array_equal(delta[:,:,0],delta[:,:,1])
        np.testing.assert_array_equal(delta[:,:,1],delta[:,:,2])
        self.assertGreater(report["changed_pixels"],0)

    def test_rgba_protection_and_transparency(self):
        gray = self.dirty(18*self.wave())
        alpha = np.full(gray.shape,255,dtype=np.uint8)
        alpha[:,:24] = 0
        rgba = np.dstack((gray,gray,gray,alpha))
        protected = np.zeros(gray.shape,dtype=bool)
        protected[80:120,80:100] = True
        original = rgba.copy()
        result,report = self.correction(rgba,strength=1,protected_mask=protected)
        np.testing.assert_array_equal(result[:,:,3],alpha)
        np.testing.assert_array_equal(result[protected],rgba[protected])
        np.testing.assert_array_equal(result[alpha==0],rgba[alpha==0])
        np.testing.assert_array_equal(rgba,original)
        self.assertGreater(report["changed_pixels"],0)

    def test_reject_unsupported_period(self):
        image = self.dirty(18*self.wave())
        with self.assertRaises(ValueError):
            correct_horizontal_bands(image,period=17)
        with self.assertRaises(ValueError):
            correct_horizontal_bands(self.clean,period=24)

    def test_invalid_parameters(self):
        image = self.dirty(18*self.wave())
        for options in (dict(strength=-1),dict(strength=2),dict(max_shift=0),
                        dict(max_harmonics=9),dict(max_harmonics=True),
                        dict(strips=3),dict(protected_mask=image)):
            with self.subTest(options=options),self.assertRaises(ValueError):
                correct_horizontal_bands(image,period=23.7,**options)
        for period in (True,float("nan"),2,300):
            with self.subTest(period=period),self.assertRaises(ValueError):
                correct_horizontal_bands(image,period=period)
