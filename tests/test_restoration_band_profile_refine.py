"""Selective full profile refinement: safety and measured acceptance."""
import unittest
try:
    import numpy as np
except ImportError:
    np=None
from archivia.restoration_band_correct_profile import preview_periodic_profile_correction


@unittest.skipIf(np is None,"Optional NumPy unavailable")
class ProfileRefinementTests(unittest.TestCase):
    def fixture(self):
        y=np.arange(768)[:,None]
        wave=12*np.cos(2*np.pi*y/24)+4*np.sin(4*np.pi*y/24)
        gray=np.rint(110+wave+np.zeros((1,256))).astype(np.uint8)
        alpha=np.full_like(gray,255)
        alpha[:8,:8]=0
        return np.dstack((gray,gray,gray,alpha))

    def test_bounded_and_protected(self):
        source=self.fixture()
        original=source.copy()
        mask=np.zeros(source.shape[:2],dtype=bool)
        mask[40:48,40:48]=True
        selection=np.ones_like(mask)
        selection[:,240:]=False
        kw=dict(period=24,mode="full",strength_percent=50,max_shift=8,
                columns=4,max_rows=4,backend="numpy",protected_mask=mask,
                selection_mask=selection)
        first,base=preview_periodic_profile_correction(source,**kw)
        actual,report=preview_periodic_profile_correction(source,refine_persistent=True,**kw)
        self.assertEqual(base["status"],"preview_ready")
        self.assertEqual(report["status"],"preview_ready")
        self.assertLessEqual(np.abs(actual.astype(int)-source.astype(int)).max(),8)
        np.testing.assert_array_equal(actual[mask|~selection|(source[:,:,3]==0)],
                                      source[mask|~selection|(source[:,:,3]==0)])
        np.testing.assert_array_equal(actual[:,:,3],source[:,:,3])
        np.testing.assert_array_equal(source,original)
        if report["refinement"]["status"]=="accepted":
            self.assertGreater(report["refinement"]["additional_changed_pixels"],0)
            self.assertGreaterEqual(report["refinement"]["mean_target_rms_gain"],.1)
        else:
            np.testing.assert_array_equal(actual,first)

    def test_default_unchanged_and_invalid_mode(self):
        image=self.fixture()
        kw=dict(period=24,mode="full",columns=4,max_rows=4,backend="numpy")
        a,ra=preview_periodic_profile_correction(image,**kw)
        b,rb=preview_periodic_profile_correction(image,refine_persistent=False,**kw)
        np.testing.assert_array_equal(a,b)
        self.assertEqual(ra,rb)
        with self.assertRaises(ValueError):
            preview_periodic_profile_correction(image,period=24,mode="remaining",
                                                 refine_persistent=True)
