"""Synthetic CPU tests for read-only local periodic residual evidence."""
import json
import unittest

from archivia.restoration_band_local import diagnose_local_band_residual

try:
    import numpy as np
except ImportError:
    np = None


@unittest.skipIf(np is None,"Optional NumPy unavailable")
class LocalBandTests(unittest.TestCase):
    def fixture(self,amplitude=8):
        y = np.arange(768)[:,None]
        x = np.arange(256)[None,:]
        return np.rint(110+.02*y+.03*x+amplitude*np.sin(2*np.pi*y/24)).astype(np.uint8)

    def diagnose(self,image,**kwargs):
        return diagnose_local_band_residual(image,period=24,**kwargs)

    def test_uniform_grid_and_serialization(self):
        image = self.fixture()
        original = image.copy()
        report = self.diagnose(image,max_rows=4)
        self.assertEqual(report["status"],"review_required")
        self.assertEqual(report["rows"],4)
        self.assertEqual(len(report["cells"]),32)
        self.assertEqual(report["supported_cells"],32)
        for cell in report["cells"]:
            self.assertAlmostEqual(cell["channels"]["luma"]["components"][0]["amplitude"],8,delta=1.)
        json.dumps(report,allow_nan=False)
        np.testing.assert_array_equal(image,original)

    def test_vertical_strength_variation(self):
        y = np.arange(768)[:,None]
        image = self.fixture(np.where(y<384,14.,2.))
        report = self.diagnose(image,max_rows=4)
        self.assertEqual(report["status"],"review_required")
        top = [c["channels"]["luma"]["rms"] for c in report["cells"] if c["row"]==0]
        bottom = [c["channels"]["luma"]["rms"] for c in report["cells"] if c["row"]==3]
        self.assertGreater(np.mean(top),4*np.mean(bottom))

    def test_horizontal_strength_variation(self):
        x = np.arange(256)[None,:]
        image = self.fixture(np.where(x<128,12.,4.))
        report = self.diagnose(image,max_rows=4)
        self.assertEqual(report["status"],"review_required")
        cells = report["cells"]
        left = [c["channels"]["luma"]["rms"] for c in cells if c["column"]<4]
        right = [c["channels"]["luma"]["rms"] for c in cells if c["column"]>=4]
        self.assertGreater(np.mean(left),2*np.mean(right))

    def test_chroma_independent_from_luma(self):
        y = np.arange(768)[:,None]
        gray = self.fixture()
        wave = np.rint(5*np.sin(2*np.pi*y/24)).astype(np.int16)
        rgb = np.stack((gray.astype(np.int16)+wave,gray,gray.astype(np.int16)-wave),axis=2).astype(np.uint8)
        report = self.diagnose(rgb,max_rows=4)
        self.assertEqual(report["status"],"review_required")
        for cell in report["cells"]:
            for name in ("red_green","blue_green"):
                component = cell["channels"][name]["components"][0]
                self.assertTrue(component["supported"])
                self.assertAlmostEqual(component["amplitude"],5,delta=1.)
        c = report["cells"][0]["channels"]
        phase = c["red_green"]["components"][0]["phase_rad"]-c["blue_green"]["components"][0]["phase_rad"]
        self.assertAlmostEqual(abs(np.angle(np.exp(1j*phase))),np.pi,delta=.15)

    def test_gray_rgb_has_no_chromatic_evidence(self):
        gray = self.fixture()
        report = self.diagnose(np.repeat(gray[:,:,None],3,axis=2))
        self.assertEqual(report["status"],"review_required")
        for cell in report["cells"]:
            self.assertEqual(cell["channels"]["red_green"]["supported_rms"],0.)
            self.assertEqual(cell["channels"]["blue_green"]["supported_rms"],0.)

    def test_protection_alpha_and_unchanged_inputs(self):
        gray = self.fixture()
        rgba = np.dstack((gray,gray,gray,np.full_like(gray,255)))
        rgba[:192,:32,3] = 0
        protection = np.zeros(gray.shape,dtype=bool)
        protection[192:384,32:64] = True
        source,mask = rgba.copy(),protection.copy()
        report = self.diagnose(rgba,max_rows=4,excluded_mask=protection)
        self.assertEqual(report["status"],"review_required")
        self.assertEqual(report["cells"][0]["status"],"insufficient_context")
        self.assertEqual(report["cells"][9]["status"],"insufficient_context")
        np.testing.assert_array_equal(rgba,source)
        np.testing.assert_array_equal(protection,mask)

    def test_local_disagreement_not_supported(self):
        image = self.fixture()
        y = np.arange(192)[:,None]
        x = np.arange(16)[None,:]
        image[:192,16:32] = np.rint(110+.02*y+.03*x-8*np.sin(2*np.pi*y/24)).astype(np.uint8)
        report = self.diagnose(image,max_rows=4)
        self.assertEqual(report["status"],"review_required")
        c = report["cells"][0]["channels"]["luma"]["components"][0]
        self.assertFalse(c["supported"])
        self.assertGreater(c["phase_difference_rad"],2.)

    def test_unsupported_and_insufficient_context(self):
        flat = np.full((768,256),120,dtype=np.uint8)
        self.assertEqual(self.diagnose(flat)["status"],"unsupported_or_ambiguous_period")
        narrow = self.fixture()[:,:96]
        self.assertEqual(self.diagnose(narrow)["status"],"insufficient_context")

    def test_validation(self):
        image = self.fixture()
        for kwargs in (dict(period=True),dict(period=float("nan")),dict(columns=3),
                       dict(max_rows=9),dict(excluded_mask=image)):
            options = dict(period=24)
            options.update(kwargs)
            with self.subTest(kwargs=kwargs),self.assertRaises(ValueError):
                diagnose_local_band_residual(image,**options)
