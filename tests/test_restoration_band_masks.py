"""Synthetic fixtures for read-only periodic mask proposals."""
import unittest
from archivia.restoration_band_masks import propose_band_mask

try:
    import numpy as np
except ImportError:
    np = None


@unittest.skipIf(np is None, "Optional NumPy unavailable")
class BandMaskTests(unittest.TestCase):
    def fixture(self, center=8., period=24., width=4., sign=1):
        y = np.arange(480)[:,None]
        x = np.arange(192)[None,:]
        distance = (y-center+period/2)%period-period/2
        truth = np.broadcast_to(np.abs(distance)<width/2,(480,192)).copy()
        image = np.rint(100+.025*y+.1*x+sign*30*truth).astype(np.uint8)
        return image,truth

    def test_phase_and_polarity(self):
        for center in (0.5,8.5,19.5):
            for sign in (1,-1):
                with self.subTest(center=center,sign=sign):
                    image,truth = self.fixture(center=center,sign=sign)
                    original = image.copy()
                    geometry,writable,report = propose_band_mask(image,period=24,margin=1)
                    self.assertEqual(report["status"],"review_required")
                    self.assertGreater((geometry & truth).sum()/truth.sum(),.90)
                    self.assertLess(geometry.mean(),.35)
                    np.testing.assert_array_equal(geometry,writable)
                    np.testing.assert_array_equal(image,original)

    def test_fractional_period(self):
        image,truth = self.fixture(center=7.2,period=23.44)
        geometry,_,report = propose_band_mask(image,period=23.44,margin=1)
        self.assertEqual(report["status"],"review_required")
        self.assertAlmostEqual(report["period"],23.44,delta=.3)
        self.assertGreater((geometry & truth).sum()/truth.sum(),.8)

    def test_margin_and_override(self):
        image,_ = self.fixture()
        narrow,_,a = propose_band_mask(image,period=24,width=3)
        wide,_,b = propose_band_mask(image,period=24,width=3,margin=1)
        self.assertEqual(a["status"],"review_required")
        self.assertEqual(b["status"],"review_required")
        self.assertEqual(a["center_px"],b["center_px"])
        self.assertFalse((narrow & ~wide).any())
        self.assertGreater(wide.sum(),narrow.sum())

    def test_protection_and_alpha(self):
        image,_ = self.fixture()
        rgba = np.dstack((image,image,image,np.full_like(image,255)))
        rgba[80:100,80:100,3] = 0
        protected = np.zeros(image.shape,dtype=bool)
        protected[120:140,100:120] = True
        original = rgba.copy()
        geometry,writable,report = propose_band_mask(rgba,period=24,margin=1,
                                                      protected_mask=protected)
        self.assertEqual(report["status"],"review_required")
        self.assertTrue((geometry & protected).any())
        self.assertTrue((geometry & (rgba[:,:,3]==0)).any())
        np.testing.assert_array_equal(writable,geometry & ~protected & (rgba[:,:,3]>0))
        np.testing.assert_array_equal(rgba,original)
        self.assertEqual(report["writable_pixels"],int(writable.sum()))
        self.assertEqual(report["geometry_pixels"],int(geometry.sum()))

    def test_unsupported_regions(self):
        image,_ = self.fixture()
        image[:,:24] = 110
        geometry,_,report = propose_band_mask(image,period=24,margin=1)
        self.assertEqual(report["status"],"review_required")
        self.assertFalse(geometry[:,:24].any())
        self.assertTrue(geometry[:,24:].any())

    def test_no_narrow_profile_or_unsupported_period(self):
        image,_ = self.fixture()
        y = np.arange(480)[:,None]
        smooth = np.broadcast_to(np.rint(120+20*np.sin(2*np.pi*y/24)),
                                  image.shape).astype(np.uint8)
        for source,period in ((smooth,24),(image,17),(np.full_like(image,120),24)):
            with self.subTest(period=period):
                geometry,writable,report = propose_band_mask(source,period=period)
                self.assertEqual(report["status"],"unavailable")
                self.assertFalse(geometry.any())
                self.assertFalse(writable.any())

    def test_width_limit(self):
        image,_ = self.fixture()
        geometry,writable,report = propose_band_mask(image,period=24,width=12)
        self.assertEqual(report["reason"],"width_limit")
        self.assertFalse(geometry.any())
        self.assertFalse(writable.any())

    def test_validation(self):
        image,_ = self.fixture()
        for kwargs in (dict(period=True),dict(period=float("nan")),
                       dict(period=24,margin=4),dict(period=24,margin=True),
                       dict(period=24,width=0),dict(period=24,width=float("inf")),
                       dict(period=24,protected_mask=image)):
            with self.subTest(kwargs=kwargs),self.assertRaises(ValueError):
                propose_band_mask(image,**kwargs)
