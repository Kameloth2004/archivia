"""Synthetic tests for the CPU contextual reconstruction motor."""
import unittest
from archivia.restoration_band_context import reconstruct_band_context
from archivia.restoration_band_masks import propose_band_mask

try:
    import numpy as np
except ImportError:
    np = None


@unittest.skipIf(np is None, "Optional NumPy unavailable")
class BandContextTests(unittest.TestCase):
    def fixture(self):
        y = np.arange(192)[:,None]
        x = np.arange(96)[None,:]
        clean = np.stack((40+y//3+x//4,70+y//3+x//4,90+y//3+x//4),axis=2).astype(np.uint8)
        mask = np.broadcast_to((y%24>=8)&(y%24<12),clean.shape[:2]).copy()
        dirty = clean.copy()
        dirty[mask] = (200,180,160)
        return clean,dirty,mask

    def test_gradient_rgb_and_unchanged_exterior(self):
        clean,dirty,mask = self.fixture()
        original = dirty.copy()
        out,report = reconstruct_band_context(dirty,mask)
        np.testing.assert_array_equal(out[~mask],dirty[~mask])
        np.testing.assert_array_equal(dirty,original)
        self.assertLessEqual(np.abs(out.astype(int)-clean.astype(int)).max(),1)
        self.assertEqual(report["reconstructed_pixels"],int(mask.sum()))
        self.assertEqual(report["skipped_pixels"],0)

    def test_grayscale_and_intensity(self):
        _,dirty,mask = self.fixture()
        gray = dirty[:,:,0].copy()
        full,_ = reconstruct_band_context(gray,mask)
        half,_ = reconstruct_band_context(gray,mask,strength_percent=50)
        zero,_ = reconstruct_band_context(gray,mask,strength_percent=0)
        np.testing.assert_array_equal(zero,gray)
        self.assertFalse(np.shares_memory(zero,gray))
        expected = (gray.astype(float)+full.astype(float))/2
        self.assertLessEqual(np.abs(half.astype(float)-expected).max(),1)

    def test_protected_and_transparent_damage_not_reference(self):
        clean,dirty,mask = self.fixture()
        alpha = np.full(mask.shape,255,dtype=np.uint8)
        alpha[9,10] = 0
        image = np.dstack((dirty,alpha))
        protected = np.zeros_like(mask)
        protected[9,11] = True
        out,report = reconstruct_band_context(image,mask,protected_mask=protected)
        np.testing.assert_array_equal(out[:,:,3],alpha)
        np.testing.assert_array_equal(out[protected],image[protected])
        np.testing.assert_array_equal(out[alpha==0],image[alpha==0])
        self.assertLessEqual(np.abs(out[10,10:12,:3].astype(int)-clean[10,10:12]).max(),1)
        self.assertEqual(report["excluded_pixels"],2)

    def test_invalid_endpoints_skip_without_searching(self):
        _,dirty,mask = self.fixture()
        protected = np.zeros_like(mask)
        protected[7,10] = True
        alpha = np.full(mask.shape,255,dtype=np.uint8)
        alpha[12,11] = 0
        image = np.dstack((dirty,alpha))
        out,report = reconstruct_band_context(image,mask,protected_mask=protected)
        np.testing.assert_array_equal(out[8:12,10:12],image[8:12,10:12])
        self.assertEqual(report["skipped_pixels"],8)

    def test_restricted_writes_do_not_split_geometry(self):
        clean,dirty,mask = self.fixture()
        writable = mask.copy()
        writable[9::24] = False
        out,report = reconstruct_band_context(dirty,mask,writable_mask=writable)
        np.testing.assert_array_equal(out[~writable],dirty[~writable])
        self.assertLessEqual(np.abs(out[writable].astype(int)-clean[writable]).max(),1)
        self.assertEqual(report["reconstructed_pixels"],int(writable.sum()))

    def test_edge_and_wide_runs_skipped(self):
        image = np.full((80,40),100,dtype=np.uint8)
        mask = np.zeros(image.shape,dtype=bool)
        mask[:3,:10] = True
        mask[-3:,:10] = True
        mask[20:34,10:20] = True
        mask[40:44,20:30] = True
        image[mask] = 200
        out,report = reconstruct_band_context(image,mask)
        self.assertEqual(report["reconstructed_pixels"],40)
        self.assertEqual(report["skipped_pixels"],200)
        self.assertTrue((out[40:44,20:30]==100).all())

    def test_tile_boundaries(self):
        image = np.full((270,1100,3),100,dtype=np.uint8)
        mask = np.zeros(image.shape[:2],dtype=bool)
        mask[124:134,:] = True
        mask[252:262,1018:1030] = True
        image[mask] = 220
        out,report = reconstruct_band_context(image,mask)
        self.assertTrue((out==100).all())
        self.assertEqual(report["reconstructed_pixels"],int(mask.sum()))

    def test_automatic_proposal_pipeline(self):
        y = np.arange(480)[:,None]
        x = np.arange(192)[None,:]
        clean = np.rint(100+.025*y+.1*x).astype(np.uint8)
        truth = np.broadcast_to((y%24>=7)&(y%24<11),clean.shape)
        dirty = clean.copy()
        dirty[truth] += 30
        geometry,writable,proposal = propose_band_mask(dirty,period=24,margin=1)
        self.assertEqual(proposal["status"],"review_required")
        out,report = reconstruct_band_context(dirty,geometry,writable_mask=writable)
        self.assertLess(np.mean(np.abs(out.astype(float)-clean)),
                        .25*np.mean(np.abs(dirty.astype(float)-clean)))
        np.testing.assert_array_equal(out[~geometry],dirty[~geometry])

    def test_validation(self):
        _,image,mask = self.fixture()
        for geometry,options in ((mask.astype(np.uint8),{}),
              (np.ones_like(mask),{}),(mask,dict(writable_mask=~mask)),
              (mask,dict(protected_mask=mask.astype(int))),
              (mask,dict(strength_percent=True)),(mask,dict(strength_percent=101)),
              (mask,dict(max_width=13))):
            with self.subTest(options=options),self.assertRaises(ValueError):
                reconstruct_band_context(image,geometry,**options)
