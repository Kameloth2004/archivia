"""Synthetic integration tests for independent band estimates."""
import unittest
from archivia.restoration_band_masks import propose_band_mask
from archivia.restoration_band_context import reconstruct_band_context
from archivia.restoration_band_correction import correct_horizontal_bands
from archivia.restoration_band_hybrid import preview_band_hybrid
from archivia.restoration_band_residual import measure_band_residual

try:
    import numpy as np
except ImportError:
    np = None


@unittest.skipIf(np is None, "Optional NumPy unavailable")
class BandHybridTests(unittest.TestCase):
    def setUp(self):
        y = np.arange(480)[:,None]
        x = np.arange(192)[None,:]
        self.clean = np.rint(100+.025*y+.1*x).astype(np.uint8)
        self.dirty = self.clean.copy()
        self.truth = np.broadcast_to((y%24>=7)&(y%24<11),self.clean.shape)
        self.dirty[self.truth] += 30
        self.geometry,self.writable,proposal = propose_band_mask(self.dirty,period=24,margin=1)
        self.assertEqual(proposal["status"],"review_required")

    def preview(self,**options):
        return preview_band_hybrid(self.dirty,self.geometry,period=24,**options)

    def test_context_endpoint(self):
        result,report,residual = self.preview(context_percent=100,strength_percent=100)
        expected,_ = reconstruct_band_context(self.dirty,self.geometry,direction="adaptive")
        np.testing.assert_array_equal(result,expected)
        self.assertEqual(report["method"],"contextual")
        self.assertGreater(residual["reduction_percent"],60)

    def test_spectral_endpoint_is_masked(self):
        result,report,_ = self.preview(context_percent=0,strength_percent=100)
        spectral,_ = correct_horizontal_bands(self.dirty,period=24,strength=1.)
        expected = self.dirty.copy()
        expected[self.geometry] = spectral[self.geometry]
        np.testing.assert_array_equal(result,expected)
        self.assertEqual(report["method"],"masked_spectral")

    def test_independent_estimates_and_single_blend(self):
        result,report,_ = self.preview(context_percent=70,strength_percent=75)
        context,_ = reconstruct_band_context(self.dirty,self.geometry,direction="adaptive")
        spectral,_ = correct_horizontal_bands(self.dirty,period=24,strength=1.)
        source = self.dirty.astype(np.float32)
        estimate = .3*spectral.astype(np.float32)+.7*context.astype(np.float32)
        expected = np.rint(source+.75*(estimate-source)).astype(np.uint8)
        expected[~self.geometry] = self.dirty[~self.geometry]
        np.testing.assert_array_equal(result,expected)
        self.assertEqual(report["method"],"hybrid")
        self.assertEqual(report["changed_pixels"],int(np.count_nonzero(result!=self.dirty)))

    def test_zero_strength_and_metrics(self):
        result,report,residual = self.preview(strength_percent=0)
        np.testing.assert_array_equal(result,self.dirty)
        self.assertFalse(np.shares_memory(result,self.dirty))
        self.assertEqual(report["changed_pixels"],0)
        self.assertEqual(residual["reduction_percent"],0.)

    def test_reduction_measured_against_source(self):
        result,report,residual = self.preview()
        measured = measure_band_residual(self.dirty,result,period=24)
        self.assertEqual(residual,measured)
        self.assertGreater(residual["reduction_percent"],40)
        self.assertEqual(report["period"],residual["period"])
        self.assertLess(np.abs(result.astype(float)-self.clean).mean(),
                        np.abs(self.dirty.astype(float)-self.clean).mean())

    def test_rgba_and_protection(self):
        alpha = np.full_like(self.dirty,255)
        alpha[80:100,80:100] = 0
        image = np.dstack((self.dirty,self.dirty-15,self.dirty+10,alpha))
        protection = np.zeros_like(self.geometry)
        protection[120:140,100:120] = True
        original = image.copy()
        geometry,writable,proposal = propose_band_mask(image,period=24,margin=1,
                                                       protected_mask=protection)
        self.assertEqual(proposal["status"],"review_required")
        result,report,_ = preview_band_hybrid(image,geometry,period=24,
                          protected_mask=protection,writable_mask=writable)
        np.testing.assert_array_equal(result[~writable],image[~writable])
        np.testing.assert_array_equal(result[:,:,3],alpha)
        np.testing.assert_array_equal(image,original)
        self.assertGreater(report["changed_pixels"],0)

    def test_restricted_mask(self):
        writable = self.writable.copy()
        writable[:100] = False
        result,report,_ = self.preview(writable_mask=writable)
        np.testing.assert_array_equal(result[~writable],self.dirty[~writable])
        self.assertEqual(report["writable_pixels"],int(writable.sum()))

    def test_invalid_reference_context_only(self):
        protection = np.zeros_like(self.geometry)
        row = int(np.flatnonzero(self.geometry[:,50])[0])
        protection[row-1,50] = True
        result,report,_ = self.preview(protected_mask=protection,
                                     context_percent=100,strength_percent=100)
        self.assertEqual(result[row,50],self.dirty[row,50])
        self.assertGreater(report["skipped_context_pixels"],0)

    def test_validation(self):
        for options in (dict(strength_percent=True),dict(context_percent=-1),
                        dict(context_percent=101),dict(direction="unknown"),
                        dict(writable_mask=~self.geometry),dict(max_width=13)):
            with self.subTest(options=options),self.assertRaises(ValueError):
                self.preview(**options)
        with self.assertRaises(ValueError):
            preview_band_hybrid(self.dirty,self.geometry,period=17)
