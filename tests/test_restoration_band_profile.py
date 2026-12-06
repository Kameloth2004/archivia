"""Synthetic checks for read-only periodic profile diagnostics."""
import json
import unittest

try:
    import numpy as np
except ImportError:
    np = None

from archivia.restoration_band_profile import diagnose_periodic_profile


@unittest.skipIf(np is None,"Optional NumPy unavailable")
class PeriodicProfileTests(unittest.TestCase):
    def fixture(self, period=24., third=4.):
        y = np.arange(768)[:,None]
        x = np.arange(256)[None,:]
        phase = 2*np.pi*y/period
        return np.rint(110+.02*y+.03*x+8*np.sin(phase)
                       +third*np.cos(3*phase)).astype(np.uint8)

    def diagnose(self,image,**kwargs):
        options = dict(period=24.,columns=8,max_rows=4)
        options.update(kwargs)
        return diagnose_periodic_profile(image,**options)

    def test_omitted_harmonic_and_read_only(self):
        image = self.fixture()
        original = image.copy()
        report = self.diagnose(image)
        self.assertEqual(report["status"],"review_required")
        self.assertEqual(report["supported_cells"],32)
        for cell in report["cells"]:
            m = cell["channels"]["luma"]
            self.assertGreater(m["remaining_rms"],2.)
            self.assertAlmostEqual(m["full_rms"]**2,
                m["modeled_rms"]**2+m["remaining_rms"]**2,places=6)
            self.assertEqual(len(m["profile"]),report["phase_bins"])
        expanded = self.diagnose(image,modeled_orders=(1,3))
        self.assertLess(expanded["cells"][0]["channels"]["luma"]["remaining_rms"],1.)
        np.testing.assert_array_equal(image,original)
        json.dumps(report,allow_nan=False)

    def test_fractional_period(self):
        report = self.diagnose(self.fixture(23.45),period=23.45)
        self.assertEqual(report["status"],"review_required")
        m = report["cells"][0]["channels"]["luma"]
        self.assertGreater(m["modeled_rms"],4.)
        self.assertGreater(m["remaining_rms"],1.5)

    def test_clean_and_inconsistent_halves(self):
        flat = np.full((768,256),120,dtype=np.uint8)
        self.assertEqual(self.diagnose(flat)["supported_cells"],0)
        # Opposite phases within each cell cancel the shared waveform.
        wave = np.rint(8*np.sin(2*np.pi*np.arange(768)/24)).astype(int)
        image = (120+wave[:,None]*np.where(np.arange(256)%32<16,1,-1)).astype(np.uint8)
        self.assertEqual(self.diagnose(image)["supported_cells"],0)

    def test_mask_alpha_and_small_image(self):
        gray = self.fixture()
        mask = np.zeros(gray.shape,dtype=bool)
        mask[:192,:32] = True
        alpha = np.full_like(gray,255)
        alpha[:192,32:64] = 0
        image = np.dstack((gray,gray,gray,alpha))
        original = image.copy()
        report = self.diagnose(image,excluded_mask=mask)
        self.assertEqual(report["cells"][0]["status"],"insufficient_context")
        self.assertEqual(report["cells"][1]["status"],"insufficient_context")
        np.testing.assert_array_equal(image,original)
        self.assertEqual(self.diagnose(gray[:32])["status"],"insufficient_context")

    def test_validation(self):
        image = self.fixture()
        for options in (dict(period=True),dict(period=float("nan")),
                        dict(modeled_orders=(12,)),dict(columns=3),
                        dict(excluded_mask=image)):
            with self.subTest(options=options),self.assertRaises(ValueError):
                self.diagnose(image,**options)
