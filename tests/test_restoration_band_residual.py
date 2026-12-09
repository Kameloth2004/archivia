"""Synthetic CPU tests of fixed-frequency before/after measurements."""
import unittest

from archivia.restoration_band_diagnostics import diagnose_horizontal_bands
from archivia.restoration_band_correction import correct_horizontal_bands
from archivia.restoration_band_residual import measure_band_residual

try:
    import numpy as np
except ImportError:
    np = None


@unittest.skipIf(np is None, "Optional NumPy unavailable")
class BandResidualTests(unittest.TestCase):
    def setUp(self):
        self.y = np.arange(360)[:, None]
        self.x = np.arange(192)[None, :]
        self.clean = 85 + .08*self.y + .15*self.x

    def image(self, amplitude=0, period=24):
        wave = np.sin(2*np.pi*self.y/period)
        return np.clip(np.rint(self.clean+amplitude*wave),0,255).astype(np.uint8)

    def measure(self, before, after, **options):
        return measure_band_residual(before,after,period=24,**options)

    def test_unchanged_exact_zero_and_no_mutation(self):
        image = self.image(18)
        before, after = image.copy(), image.copy()
        report = self.measure(before,after)
        self.assertEqual(report["reduction_percent"],0.)
        self.assertEqual(report["before_rms"],report["after_rms"])
        self.assertEqual(report["compared_strips"],8)
        np.testing.assert_array_equal(before,image)
        np.testing.assert_array_equal(after,image)

    def test_known_amplitude_reduction(self):
        report = self.measure(self.image(20),self.image(5))
        self.assertAlmostEqual(report["reduction_percent"],75.,delta=2.)
        self.assertAlmostEqual(report["before_rms"],20/np.sqrt(2),delta=.3)
        self.assertAlmostEqual(report["after_rms"],5/np.sqrt(2),delta=.3)
        self.assertEqual(report["orders"],[1])

    def test_weak_residual_and_sparse_outliers(self):
        before = self.image(20)
        for amplitude in (2,3,5):
            with self.subTest(amplitude=amplitude):
                preview = self.image(amplitude)
                report = self.measure(before,preview)
                self.assertAlmostEqual(report['reduction_percent'],
                                       100*(1-amplitude/20),delta=2.)
                self.assertAlmostEqual(report['after_rms'],amplitude/np.sqrt(2),delta=.3)
        preview = self.image(5)
        preview[::7,::24] = 255
        preview[3::7,1::24] = 0
        report = self.measure(before,preview)
        self.assertAlmostEqual(report['reduction_percent'],75.,delta=2.)

    def test_nearly_removed_pattern_still_measurable(self):
        clean = self.image()
        self.assertFalse(diagnose_horizontal_bands(clean)["candidates"])
        report = self.measure(self.image(18),clean)
        self.assertGreater(report["reduction_percent"],98.)
        self.assertGreaterEqual(report["after_rms"],0.)

    def test_amplification_and_phase_inversion(self):
        before = self.image(10)
        self.assertAlmostEqual(self.measure(before,self.image(20))["reduction_percent"],
                               -100.,delta=5.)
        self.assertAlmostEqual(self.measure(before,self.image(-10))["reduction_percent"],
                               0.,delta=3.)

    def test_regional_rms_aggregation(self):
        before = self.image(16)
        after = self.image(np.where(self.x<96,4,12))
        report = self.measure(before,after)
        expected = 100*(1-np.sqrt((4**2+12**2)/2)/16)
        self.assertAlmostEqual(report["reduction_percent"],expected,delta=2.)
        self.assertEqual([r["strip_index"] for r in report["regions"]],list(range(8)))
        self.assertLess(report["regions"][0]["after_rms"],report["regions"][-1]["after_rms"])

    def test_harmonics_are_included_even_after_correction(self):
        image = np.rint(self.clean+24*(self.y%24<2)).astype(np.uint8)
        after,_ = correct_horizontal_bands(image,period=24,strength=1)
        report = self.measure(image,after)
        self.assertIn(2,report["orders"])
        self.assertIn(3,report["orders"])
        self.assertGreater(report["reduction_percent"],40.)

    def test_protection_transparency_and_equal_sampling(self):
        gray = self.image(18)
        alpha = np.full(gray.shape,255,dtype=np.uint8)
        alpha[:,:24] = 0
        before = np.dstack((gray,gray,gray,alpha))
        after = before.copy()
        after[:,:48,:3] = 0
        protected = np.zeros(gray.shape,dtype=bool)
        protected[:,24:48] = True
        report = self.measure(before,after,protected_mask=protected)
        self.assertEqual(report["compared_strips"],6)
        self.assertEqual(report["reduction_percent"],0.)
        self.assertEqual([r["strip_index"] for r in report["regions"]],list(range(2,8)))
        after[:,:,3] = 255
        with self.assertRaises(ValueError):
            self.measure(before,after,protected_mask=protected)

    def test_reject_incompatible_input_and_unsupported_period(self):
        image = self.image(18)
        for preview in (image[:-1],image.astype(float),None):
            with self.subTest(preview_type=type(preview)),self.assertRaises(ValueError):
                self.measure(image,preview)
        for period in (True,float("nan"),2,17):
            with self.subTest(period=period),self.assertRaises(ValueError):
                measure_band_residual(image,image,period=period)
        with self.assertRaises(ValueError):
            self.measure(self.image(),self.image())
        with self.assertRaises(ValueError):
            self.measure(image,image,protected_mask=image)
