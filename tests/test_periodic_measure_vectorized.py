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
