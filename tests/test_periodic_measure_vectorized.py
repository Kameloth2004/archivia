"""Exact numerical parity for the experimental periodic measurement."""
import unittest
import math
try:
    import numpy as np
except ImportError:
    np = None

from archivia.restoration_band_profile import _measure, _measure_vectorized


@unittest.skipIf(np is None, "NumPy unavailable")
class VectorizedMeasureTests(unittest.TestCase):
    def test_exact_parity(self):
        rng = np.random.default_rng(314)
        for period in (3., 7.25, 23.45, 24., 63.5, 128.):
            bins = max(16, 2*math.ceil(period))
            n = math.ceil(period*8)+2
            for start in (0, 137):
                t = np.arange(n)+start
                for amplitude in (0., .75, 8.):
                    first = amplitude*np.sin(2*np.pi*t/period)
                    second = first.copy()
                    if amplitude:
                        second += rng.normal(0,.2,n)
                    for orders in ([], [1], list(range(1,math.ceil(period/2)))):
                        with self.subTest(period=period,start=start,amplitude=amplitude,orders=len(orders)):
                            a = _measure(first,second,start,period,bins,orders)
                            b = _measure_vectorized(first,second,start,period,bins,orders)
                            self.assertEqual(a,b)

    def test_unequal_cycle_counts(self):
        rng = np.random.default_rng(42)
        a,b = rng.normal(size=170),rng.normal(size=215)
        self.assertEqual(_measure(a,b,0,24.,48,[1,2]),
                         _measure_vectorized(a,b,0,24.,48,[1,2]))

    def test_insufficient_cycles(self):
        a = np.zeros(32)
        self.assertIsNone(_measure_vectorized(a,a,0,24.,48,[1]))


    def test_integrated_diagnostic_and_preview(self):
        from unittest.mock import patch
        from archivia import restoration_band_profile as profile
        from archivia.restoration_band_correct_profile import preview_periodic_profile_correction
        y,x = np.arange(768)[:,None],np.arange(256)[None,:]
        phase = 2*np.pi*y/24.
        base = 110+.02*y+.03*x+8*np.sin(phase)+5*np.cos(3*phase)
        gray = np.rint(base).astype(np.uint8)
        image = np.dstack((gray,gray,gray,np.full_like(gray,255)))
        mask = np.zeros(gray.shape,dtype=bool)
        mask[80:88,80:88] = True
        image[40:48,40:48,3] = 0
        source = image.copy()
        kwargs = dict(period=24.,modeled_orders=(1,2),backend="numpy",max_rows=4)
        expected = None
        with patch.object(profile,"_measure_vectorized",side_effect=profile._measure):
            expected = profile.diagnose_periodic_profile(image,excluded_mask=mask,**kwargs)
            refs = [preview_periodic_profile_correction(image,protected_mask=mask,
                        mode=mode,strength_percent=100,**kwargs) for mode in ("full","remaining")]
        with patch.object(profile,"_measure_vectorized",wraps=profile._measure_vectorized) as measured:
            actual = profile.diagnose_periodic_profile(image,excluded_mask=mask,**kwargs)
            self.assertGreater(measured.call_count,0)
            self.assertEqual(expected,actual)
            for mode,(pixels,report) in zip(("full","remaining"),refs):
                count = measured.call_count
                result,metrics = preview_periodic_profile_correction(image,protected_mask=mask,
                        mode=mode,strength_percent=100,**kwargs)
                self.assertGreater(measured.call_count,count)
                np.testing.assert_array_equal(result,pixels)
                self.assertEqual(metrics,report)
        np.testing.assert_array_equal(image,source)
