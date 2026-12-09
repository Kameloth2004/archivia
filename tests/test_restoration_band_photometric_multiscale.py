"""Regression and spatial validation of multiscale photometric diagnostics."""
import json
import unittest
try:
    import numpy as np
except ImportError:
    np = None
from archivia.restoration_band_photometric import diagnose_photometric_bands
from archivia.restoration_band_photometric_multiscale import (
    diagnose_photometric_multiscale, _matched_evidence)


@unittest.skipIf(np is None,"Optional NumPy unavailable")
class MultiscalePhotometricTests(unittest.TestCase):
    def test_matched_slope_and_disjoint_validation(self):
        records=[]
        for tile in range(4):
            for cycle in range(8):
                for level,band in ((50.,0),(150.,3)):
                    # A spatial nuisance intercept cancels in the paired contrast.
                    c=(8+tile-level*.025)*np.exp(-1j*.7)
                    records.append((tile,cycle,0,band,level,np.array([c,2+0j])))
        result=_matched_evidence(records,(1,2))
        self.assertEqual(result["status"],"review_required")
        first,second=result["harmonics"]
        self.assertEqual(first["status"],"review_required")
        self.assertLess(first["validation_rms"]["spatial"],1e-10)
        self.assertLess(first["validation_rms"]["cycles"],1e-10)
        self.assertGreater(first["median_shadow_minus_bright_amplitude"],2)
        self.assertEqual(second["status"],"weak_or_inconsistent")
        json.dumps(result,allow_nan=False)

    def test_spatially_confounded_slope_rejected(self):
        records=[]
        for tile in range(4):
            for cycle in range(8):
                for level,band in ((50.,0),(150.,3)):
                    c=8+(-1)**tile*level*.025
                    records.append((tile,cycle,0,band,level,c+0j))
        report=_matched_evidence(records,(1,))
        self.assertEqual(report["status"],"no_consistent_evidence")

    def test_unmatched_tones_are_not_pooled(self):
        records=[(tile,cycle,0,tile%2,50.+100*(tile%2),8+0j)
                 for tile in range(4) for cycle in range(8)]
        self.assertEqual(_matched_evidence(records,(1,))["matched_groups"],0)

    def test_multiscale_reference_and_read_only(self):
        y=np.arange(768)[:,None]
        base=np.tile(np.repeat([40.,75.,115.,150.,190.,230.],8),8)[None,:]
        image=np.rint(base+6*np.cos(2*np.pi*y/23.45)).astype(np.uint8)
        original=image.copy()
        mask=np.zeros(image.shape,dtype=bool)
        mask[:24,:48]=True
        mask_before=mask.copy()
        report=diagnose_photometric_multiscale(image,period=23.45,excluded_mask=mask)
        self.assertEqual(len(report["scales"]),4)
        for scale in report["scales"]:
            rows,cols=scale["requested_grid"]
            expected=diagnose_photometric_bands(image,period=23.45,excluded_mask=mask,
                                                columns=cols,max_rows=rows)
            self.assertEqual(scale["cells"],expected["cells"])
        self.assertEqual(report["matched"]["grid"],[4,4])
        self.assertGreater(report["matched"]["matched_groups"],0)
        np.testing.assert_array_equal(image,original)
        np.testing.assert_array_equal(mask,mask_before)
        json.dumps(report,allow_nan=False)

    def test_rejection_and_exclusion_counters(self):
        image=np.full((480,192),120,dtype=np.uint8)
        report=diagnose_photometric_multiscale(image,period=24)
        self.assertEqual(report["status"],"no_consistent_evidence")
        self.assertTrue(report["scales"][0]["rejection_counts"])
        excluded=diagnose_photometric_multiscale(image,period=24,
                                                 excluded_mask=np.ones_like(image,dtype=bool))
        self.assertEqual(excluded["matched"]["samples"],0)
        self.assertGreater(excluded["matched"]["sampling"]["excluded_column_cycles"],0)

    def test_invalid_orders(self):
        image=np.full((192,48),120,dtype=np.uint8)
        for orders in ((),(2,),(1,1),(1,12),(1,True)):
            with self.subTest(orders=orders),self.assertRaises(ValueError):
                diagnose_photometric_multiscale(image,period=24,orders=orders)
