"""Synthetic regression tests for adaptive profile correction."""
import json
import unittest

try:
    import numpy as np
except ImportError:
    np = None

from archivia.restoration_band_correct_profile import preview_periodic_profile_correction
from archivia.restoration_band_profile import diagnose_periodic_profile


@unittest.skipIf(np is None,"Optional NumPy unavailable")
class ProfileCorrectionTests(unittest.TestCase):
    def fixture(self,period=24.,third=5.):
        y = np.arange(768)[:,None]
        x = np.arange(256)[None,:]
        phase = 2*np.pi*y/period
        clean = 110+.02*y+.03*x
        return np.rint(clean+8*np.sin(phase)+third*np.cos(3*phase)).astype(np.uint8)

    def preview(self,image,**kwargs):
        options = dict(period=24.,columns=8,max_rows=4,strength_percent=75)
        options.update(kwargs)
        return preview_periodic_profile_correction(image,**options)

    def test_remaining_mode_reduces_omitted_waveform(self):
        image = self.fixture()
        source = image.copy()
        result,report = self.preview(image)
        self.assertEqual(report["status"],"preview_ready")
        self.assertGreater(report["changed_pixels"],0)
        self.assertEqual(report["changed_pixels"],np.count_nonzero(result!=image))
        self.assertLessEqual(np.abs(result.astype(int)-image.astype(int)).max(),8)
        for region in report["regions"]:
            m = region["channels"]["luma"]
            self.assertLess(m["after_rms"],m["before_rms"])
            self.assertLessEqual(m["modeled_after_rms"]-m["modeled_before_rms"],.25)
        np.testing.assert_array_equal(image,source)
        json.dumps(report,allow_nan=False)

    def test_full_mode_and_fractional_period(self):
        image = self.fixture(23.45)
        result,report = self.preview(image,period=23.45,mode="full")
        self.assertEqual(report["status"],"preview_ready")
        self.assertGreater(report["changed_pixels"],0)
        self.assertLessEqual(report["max_applied_shift"],8)

    def test_masks_alpha_and_shift_limit(self):
        gray = self.fixture()
        alpha = np.full_like(gray,255)
        alpha[40:48,40:48] = 0
        image = np.dstack((gray,gray,gray,alpha))
        protected = np.zeros(gray.shape,dtype=bool)
        protected[80:88,80:88] = True
        selection = np.zeros(gray.shape,dtype=bool)
        selection[:384] = True
        result,report = self.preview(image,protected_mask=protected,
            selection_mask=selection,max_shift=3,correct_chroma=False)
        self.assertGreater(report["changed_pixels"],0)
        np.testing.assert_array_equal(result[~selection|protected|(alpha==0)],
                                      image[~selection|protected|(alpha==0)])
        np.testing.assert_array_equal(result[:,:,3],alpha)
        self.assertLessEqual(np.abs(result.astype(int)-image.astype(int)).max(),3)

    def test_clean_and_zero_strength(self):
        flat = np.full((768,256),120,dtype=np.uint8)
        result,report = self.preview(flat)
        self.assertEqual(report["status"],"no_eligible_components")
        np.testing.assert_array_equal(result,flat)
        image = self.fixture()
        result,report = self.preview(image,strength_percent=0)
        self.assertEqual(report["status"],"no_changes")
        np.testing.assert_array_equal(result,image)

    def test_fundamental_alone_does_not_authorize_remainder(self):
        image = self.fixture(third=0.)
        diagnosis = diagnose_periodic_profile(image,period=24.,max_rows=4)
        self.assertTrue(diagnosis["cells"][0]["channels"]["luma"]["supported"])
        self.assertFalse(diagnosis["cells"][0]["channels"]["luma"]["remaining_supported"])
        result,report = self.preview(image)
        self.assertEqual(report["status"],"no_eligible_components")
        np.testing.assert_array_equal(result,image)

    def test_shift_cap_telemetry_and_monotonic_limits(self):
        image = self.fixture()
        source = image.copy()
        tight,low = self.preview(image,mode="full",strength_percent=100,max_shift=2)
        loose,high = self.preview(image,mode="full",strength_percent=100,max_shift=16)
        self.assertEqual(low["status"],"preview_ready")
        self.assertEqual(high["status"],"preview_ready")
        self.assertEqual(low["max_applied_shift"],2)
        self.assertGreater(high["max_applied_shift"],2)
        self.assertGreater(low["shift_limited_pixels"],0)
        self.assertEqual(high["shift_limited_pixels"],0)
        self.assertLessEqual(np.abs(loose.astype(int)-image.astype(int)).max(),16)
        self.assertFalse(np.array_equal(tight,loose))
        np.testing.assert_array_equal(image,source)

    def test_shift_cap_counter_respects_selection(self):
        image = self.fixture()
        selection = np.zeros(image.shape,dtype=bool)
        selection[:384] = True
        result,report = self.preview(image,mode="full",strength_percent=100,
                                     max_shift=2,selection_mask=selection)
        self.assertEqual(report["status"],"preview_ready")
        self.assertGreater(report["shift_limited_pixels"],0)
        self.assertLessEqual(report["shift_limited_pixels"],int(selection.sum()))
        np.testing.assert_array_equal(result[~selection],image[~selection])

    def test_validation(self):
        image = self.fixture()
        for options in (dict(mode="bad"),dict(strength_percent=True),
                        dict(max_shift=26),dict(selection_mask=image),
                        dict(correct_chroma=1)):
            with self.subTest(options=options),self.assertRaises(ValueError):
                self.preview(image,**options)
