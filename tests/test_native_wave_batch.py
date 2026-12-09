import unittest
from unittest.mock import patch

try:
    import numpy as np
except ImportError:
    np = None
from archivia import native_bridge as bridge

@unittest.skipIf(np is None,"NumPy unavailable")
class NativeWaveBatchTests(unittest.TestCase):
    def args(self,h=17,w=31,count=5):
        from archivia.restoration_band_correct_local import _axis_weights
        rng = np.random.default_rng(123)
        iy,wy = _axis_weights(0,h,0,h)
        ix,wx = _axis_weights(0,w,0,w)
        nodes = rng.normal(size=(count,3,6))+1j*rng.normal(size=(count,3,6))
        phases = np.exp(2j*np.pi*np.arange(1,count+1)[:,None]*np.arange(h)[None,:]/23.45)
        return nodes[:,:,::2],iy,ix,wy,wx,phases

    def test_numpy_reference_and_fallback(self):
        args = self.args()
        nodes,y,x,a,b,p = args
        expected = np.zeros((y.size,x.size))
        for n,phase in zip(nodes,p):
            expected += bridge.wave(n,y,x,a,b,phase,backend="numpy")
        with patch.object(bridge,"_native",None):
            np.testing.assert_array_equal(bridge.wave_batch(*args,backend="auto"),expected)
            with self.assertRaises(RuntimeError):
                bridge.wave_batch(*args,backend="native")

    def test_exact_single_native_parity(self):
        if not bridge.wave_batch_available():
            self.skipTest("Native wave batch unavailable")
        for h,w in ((1,1),(17,31),(128,512)):
            for count in (0,1,2,5,11):
                with self.subTest(h=h,w=w,count=count):
                    args = self.args(h,w,count)
                    copies = [v.copy() for v in args]
                    expected = bridge.wave_batch(*args,backend="native_single")
                    actual = bridge.wave_batch(*args,backend="native")
                    np.testing.assert_array_equal(actual,expected)
                    np.testing.assert_allclose(actual,bridge.wave_batch(*args,backend="numpy"),
                                               rtol=1e-12,atol=1e-12)
                    for v,c in zip(args,copies):
                        np.testing.assert_array_equal(v,c)

    def test_invalid_inputs(self):
        args = list(self.args())
        args[1][0] = -1
        with self.assertRaises(ValueError):
            bridge.wave_batch(*args)
        args = list(self.args())
        args[5] = args[5][:,:-1]
        with self.assertRaises(ValueError):
            bridge.wave_batch(*args)
