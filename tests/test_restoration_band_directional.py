"""Synthetic tests of bounded directional contextual interpolation."""
import unittest
from archivia.restoration_band_context import reconstruct_band_context

try:
    import numpy as np
except ImportError:
    np = None


@unittest.skipIf(np is None, "Optional NumPy unavailable")
class BandDirectionalTests(unittest.TestCase):
    def fixture(self,slope=1):
        y,x = np.indices((80,240))
        clean = np.where(x>=120+slope*(y-40),190,60).astype(np.uint8)
        mask = (y>=37)&(y<43)
        dirty = clean.copy()
        dirty[mask] = 245
        return clean,dirty,mask

    def test_diagonal_edges(self):
        for slope in (-2,-1,-.5,.5,1,2):
            with self.subTest(slope=slope):
                clean,dirty,mask = self.fixture(slope)
                vertical,_ = reconstruct_band_context(dirty,mask)
                adaptive,report = reconstruct_band_context(dirty,mask,direction="adaptive")
                error = lambda img: np.abs(img.astype(float)-clean).sum()
                self.assertLess(error(adaptive),.5*error(vertical))
                self.assertGreater(report["directional_pixels"],0)
                np.testing.assert_array_equal(adaptive[~mask],dirty[~mask])

    def test_flat_and_vertical_edges(self):
        for slope in (0,):
            clean,dirty,mask = self.fixture(slope)
            adaptive,report = reconstruct_band_context(dirty,mask,direction="adaptive")
            np.testing.assert_array_equal(adaptive,clean)
            self.assertEqual(report["directional_pixels"],0)

    def test_rgb_and_alpha(self):
        clean,dirty,mask = self.fixture()
        rgba = np.stack((dirty,dirty//2,255-dirty,np.full_like(dirty,255)),axis=2)
        rgba[38,120,3] = 0
        protection = np.zeros_like(mask)
        protection[39,121] = True
        original = rgba.copy()
        out,report = reconstruct_band_context(rgba,mask,direction="adaptive",
                                             protected_mask=protection)
        np.testing.assert_array_equal(out[:,:,3],rgba[:,:,3])
        np.testing.assert_array_equal(out[protection],rgba[protection])
        np.testing.assert_array_equal(out[rgba[:,:,3]==0],rgba[rgba[:,:,3]==0])
        np.testing.assert_array_equal(out[~mask],rgba[~mask])
        np.testing.assert_array_equal(rgba,original)
        self.assertGreater(report["directional_pixels"],0)

    def test_invalid_reference_skips(self):
        _,dirty,mask = self.fixture()
        protection = np.zeros_like(mask)
        protection[36,:] = True
        out,report = reconstruct_band_context(dirty,mask,direction="adaptive",
                                             protected_mask=protection)
        np.testing.assert_array_equal(out,dirty)
        self.assertEqual(report["skipped_pixels"],int(mask.sum()))
        self.assertEqual(report["directional_pixels"],0)

    def test_protected_directional_patches_fall_back(self):
        _,dirty,mask = self.fixture()
        protection = np.zeros_like(mask)
        protection[36,::3] = True
        vertical,_ = reconstruct_band_context(dirty,mask,protected_mask=protection)
        adaptive,report = reconstruct_band_context(dirty,mask,protected_mask=protection,
                                                   direction="adaptive")
        np.testing.assert_array_equal(adaptive,vertical)
        self.assertEqual(report["directional_pixels"],0)

    def test_tile_boundary_consistency(self):
        y,x = np.indices((270,1100))
        clean = np.where(x>=1024+y-128,190,60).astype(np.uint8)
        mask = (y>=124)&(y<132)
        dirty = clean.copy()
        dirty[mask] = 245
        full,_ = reconstruct_band_context(dirty,mask,direction="adaptive")
        crop,_ = reconstruct_band_context(dirty[110:150,990:1060],
                 mask[110:150,990:1060],direction="adaptive")
        np.testing.assert_array_equal(full[120:140,1000:1050],crop[10:30,10:60])

    def test_validation_and_zero_strength(self):
        _,dirty,mask = self.fixture()
        with self.assertRaises(ValueError):
            reconstruct_band_context(dirty,mask,direction="unknown")
        out,report = reconstruct_band_context(dirty,mask,direction="adaptive",
                                             strength_percent=0)
        np.testing.assert_array_equal(out,dirty)
        self.assertEqual(report["directional_pixels"],0)
