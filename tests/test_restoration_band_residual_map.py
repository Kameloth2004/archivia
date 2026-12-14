"""Regression tests for read-only before/after residual maps."""
import json
import unittest
try:
    import numpy as np
except ImportError:
    np=None
from archivia.restoration_band_residual_map import compare_periodic_residuals


@unittest.skipIf(np is None,"Optional NumPy unavailable")
class ResidualMapTests(unittest.TestCase):
    def test_local_residual_and_read_only(self):
        y=np.arange(768)[:,None]
        wave=8*np.cos(2*np.pi*y/24)+3*np.sin(4*np.pi*y/24)
        original=np.rint(120+wave+np.zeros((1,256))).astype(np.uint8)
        corrected=original.copy()
        corrected[:,:128]=120
        copies=(original.copy(),corrected.copy())
        report=compare_periodic_residuals(original,corrected,period=24,columns=4,max_rows=4,backend="numpy")
        self.assertEqual(report["measured_cells"],16)
        self.assertTrue(report["hotspots"])
        self.assertTrue(all(c["column"]>=2 for c in report["hotspots"]))
        for cell in report["cells"]:
            m=cell["channels"]["luma"]
            if cell["column"]<2:
                self.assertAlmostEqual(m["after_rms"],0)
                self.assertGreater(m["before_rms"],4)
            else:
                self.assertEqual(m["before_rms"],m["after_rms"])
        np.testing.assert_array_equal(original,copies[0])
        np.testing.assert_array_equal(corrected,copies[1])
        json.dumps(report,allow_nan=False)

    def test_mask_and_validation(self):
        image=np.full((384,128),120,dtype=np.uint8)
        mask=np.ones(image.shape,dtype=bool)
        report=compare_periodic_residuals(image,image,period=24,columns=4,excluded_mask=mask)
        self.assertEqual(report["measured_cells"],0)
        self.assertEqual(report["hotspots"],[])
        with self.assertRaises(ValueError):
            compare_periodic_residuals(image,image[:10],period=24)
        with self.assertRaises(ValueError):
            compare_periodic_residuals(image,image,period=24,orders=(12,))
