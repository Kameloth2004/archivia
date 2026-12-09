"""Synthetic tests for bounded local periodic correction."""
import unittest
import json

from archivia.restoration_band_correct_local import (
    preview_local_band_correction, _coefficient_nodes, _axis_weights, _wave)

try:
    import numpy as np
except ImportError:
    np = None


@unittest.skipIf(np is None,"Optional NumPy unavailable")
class LocalCorrectionTests(unittest.TestCase):
    def setUp(self):
        self.y = np.arange(768)[:,None]
        self.x = np.arange(256)[None,:]
        self.clean = 110+.02*self.y+.03*self.x
        self.wave = np.sin(2*np.pi*self.y/24)

    def fixture(self,amplitude=8):
        return np.rint(self.clean+amplitude*self.wave).astype(np.uint8)

    def preview(self,image,**kwargs):
        options = dict(period=24,max_rows=4,strength_percent=100)
        options.update(kwargs)
        return preview_local_band_correction(image,**options)

    def test_uniform_luminance_and_metrics(self):
        image = self.fixture()
        original = image.copy()
        result,report = self.preview(image)
        self.assertEqual(report["status"],"preview_ready")
        self.assertEqual(report["eligible_cells"],32)
        self.assertGreater(report["channels"]["luma"]["reduction_percent"],80)
        self.assertLess(np.abs(result.astype(float)-self.clean).mean(),1.5)
        np.testing.assert_array_equal(image,original)
        json.dumps(report,allow_nan=False)

    def test_strong_top_weak_bottom(self):
        image = self.fixture(np.where(self.y<384,12.,.25))
        result,report = self.preview(image)
        self.assertEqual(report["status"],"preview_ready")
        np.testing.assert_array_equal(result[384:],image[384:])
        self.assertLess(np.abs(result[:384].astype(float)-self.clean[:384]).mean(),
                        .5*np.abs(image[:384].astype(float)-self.clean[:384]).mean())
        self.assertLess(report["eligible_cells"],32)

    def test_region_metrics_match_global_fixed_measurement(self):
        image = self.fixture()
        _, report = self.preview(image)
        regions = report["regions"]
        self.assertEqual(len(regions), report["eligible_cells"])
        self.assertEqual(len({(r["row"], r["column"]) for r in regions}), len(regions))
        metrics = [r["channels"]["luma"] for r in regions]
        count = sum(m["components"] for m in metrics)
        self.assertEqual(count, report["channels"]["luma"]["components"])
        for key in ("before_rms", "after_rms"):
            combined = np.sqrt(sum(m[key]**2*m["components"] for m in metrics)/count)
            self.assertAlmostEqual(combined, report["channels"]["luma"][key])
        for region in regions:
            y0,y1,x0,x1 = region["bounds"]
            self.assertTrue(0 <= y0 < y1 <= image.shape[0])
            self.assertTrue(0 <= x0 < x1 <= image.shape[1])
            m = region["channels"]["luma"]
            self.assertAlmostEqual(m["reduction_percent"],
                                   100*(1-m["after_rms"]/m["before_rms"]))
        json.dumps(report, allow_nan=False)

    def test_region_metrics_exclude_inactive_and_show_persistence(self):
        image = self.fixture(np.where(self.y<384,12.,.25))
        _, report = self.preview(image, strength_percent=0)
        self.assertTrue(report["regions"])
        for region in report["regions"]:
            self.assertLessEqual(region["bounds"][1],384)
            m = region["channels"]["luma"]
            self.assertAlmostEqual(m["before_rms"],m["after_rms"])
            self.assertEqual(m["status"],"persistent")
        flat = np.full(self.clean.shape,120,dtype=np.uint8)
        _, report = self.preview(flat)
        self.assertEqual(report["regions"],[])

    def test_refinement_improves_persistent_regions_within_total_budget(self):
        image = self.fixture(10)
        first,initial = self.preview(image,strength_percent=50)
        result,report = self.preview(image,strength_percent=50,refine_persistent=True)
        self.assertEqual(report["refinement"]["status"],"accepted")
        self.assertGreater(report["refinement"]["additional_changed_pixels"],0)
        self.assertLess(report["channels"]["luma"]["after_rms"],
                        initial["channels"]["luma"]["after_rms"])
        self.assertLessEqual(np.abs(result.astype(int)-image.astype(int)).max(),12)
        self.assertLessEqual(np.abs(result.astype(int)-first.astype(int)).max(),4)
        self.assertEqual(report["changed_pixels"],np.count_nonzero(result!=image))
        json.dumps(report,allow_nan=False)

    def test_refinement_preserves_protection_and_clean_regions(self):
        gray = self.fixture(np.where(self.y<384,10.,.25))
        alpha = np.full_like(gray,255)
        alpha[40:48,40:48] = 0
        image = np.dstack((gray,gray,gray,alpha))
        source = image.copy()
        protection = np.zeros(gray.shape,dtype=bool)
        protection[80:88,80:88] = True
        selection = np.zeros(gray.shape,dtype=bool)
        selection[:384] = True
        result,report = self.preview(image,strength_percent=50,refine_persistent=True,
            protected_mask=protection,selection_mask=selection)
        np.testing.assert_array_equal(result[~selection|protection|(alpha==0)],
                                      source[~selection|protection|(alpha==0)])
        np.testing.assert_array_equal(result[:,:,3],alpha)
        np.testing.assert_array_equal(image,source)
        self.assertLessEqual(report["max_applied_shift"],12)

    def test_refinement_zero_strength_and_validation(self):
        image = self.fixture()
        result,report = self.preview(image,strength_percent=0,refine_persistent=True)
        np.testing.assert_array_equal(result,image)
        self.assertEqual(report["refinement"]["status"],"no_targets")
        with self.assertRaises(ValueError):
            self.preview(image,refine_persistent=1)

    def test_shared_boundaries_and_inactive_cells(self):
        values = np.array([[8+2j,4+1j],[2-1j,0j]])
        active = np.array([[True,True],[True,False]])
        nodes = _coefficient_nodes(values,active)
        self.assertEqual(nodes[1,2],6+1.5j)
        self.assertEqual(nodes[2,1],5+.5j)
        self.assertEqual(nodes[2,2],0j)
        self.assertFalse(nodes[2:,2:].any())
        # Both cells share the same boundary coefficient; smoothstep
        # approaches it without a first-derivative discontinuity.
        phase = np.ones(1,dtype=complex)
        a = _wave(nodes[:3,:3],np.array([0]),np.array([1]),
                  np.array([1.]),np.array([1.]),phase)
        b = _wave(nodes[:3,2:],np.array([0]),np.array([0]),
                  np.array([1.]),np.array([0.]),phase)
        np.testing.assert_allclose(a,b)
        _,weight = _axis_weights(0,100,0,100)
        self.assertGreater(weight[0],0)
        self.assertLess(weight[0],.001)

    def test_luma_only_preserves_rgb_differences(self):
        gray = self.fixture()
        image = np.stack((gray+12,gray,gray-8),axis=2)
        result,report = self.preview(image,correct_chroma=False)
        diff = result.astype(int)-image.astype(int)
        np.testing.assert_array_equal(diff[:,:,0],diff[:,:,1])
        np.testing.assert_array_equal(diff[:,:,1],diff[:,:,2])
        self.assertGreater(report["channels"]["luma"]["reduction_percent"],80)

    def test_chroma_only_preserves_luma_with_rounding(self):
        gray = self.fixture()
        wave = np.rint(8*self.wave).astype(np.int16)
        image = np.stack((gray.astype(int)+wave,gray,gray.astype(int)-wave),
                         axis=2).astype(np.uint8)
        result,report = self.preview(image,correct_luma=False)
        self.assertGreater(report["channels"]["red_green"]["reduction_percent"],70)
        self.assertGreater(report["channels"]["blue_green"]["reduction_percent"],70)
        delta = (result.astype(float)-image) @ np.array([.2126,.7152,.0722])
        self.assertLessEqual(np.abs(delta).max(),.500001)

    def test_protection_alpha_and_selection(self):
        gray = self.fixture()
        alpha = np.full_like(gray,255)
        alpha[40:60,40:60] = 0
        image = np.dstack((gray,gray,gray,alpha))
        protected = np.zeros(gray.shape,dtype=bool)
        protected[200:210,100:110] = True
        selection = np.zeros(gray.shape,dtype=bool)
        selection[:384] = True
        source = image.copy()
        result,report = self.preview(image,protected_mask=protected,selection_mask=selection)
        np.testing.assert_array_equal(result[~selection | protected | (alpha==0)],
                                      image[~selection | protected | (alpha==0)])
        np.testing.assert_array_equal(result[:,:,3],alpha)
        np.testing.assert_array_equal(image,source)
        self.assertGreater(report["changed_pixels"],0)

    def test_shift_limit_and_zero_strength(self):
        image = self.fixture(20)
        result,report = self.preview(image,max_shift=3)
        self.assertGreater(report["changed_pixels"],0)
        self.assertLessEqual(np.abs(result.astype(int)-image.astype(int)).max(),3)
        self.assertEqual(report["max_applied_shift"],3)
        zero,report = self.preview(image,strength_percent=0)
        np.testing.assert_array_equal(zero,image)
        self.assertEqual(report["changed_pixels"],0)
        self.assertAlmostEqual(report["channels"]["luma"]["reduction_percent"],0.)

    def test_no_evidence_and_disabled_components(self):
        flat = np.full(self.clean.shape,120,dtype=np.uint8)
        result,report = self.preview(flat)
        np.testing.assert_array_equal(result,flat)
        self.assertNotEqual(report["status"],"preview_ready")
        image = self.fixture()
        result,report = self.preview(image,correct_luma=False,correct_chroma=False)
        np.testing.assert_array_equal(result,image)
        self.assertEqual(report["status"],"no_eligible_components")

    def test_validation(self):
        image = self.fixture()
        for options in (dict(strength_percent=True),dict(strength_percent=101),
                        dict(correct_luma=1),dict(max_shift=26),
                        dict(selection_mask=image),dict(protected_mask=image)):
            with self.subTest(options=options),self.assertRaises(ValueError):
                self.preview(image,**options)
