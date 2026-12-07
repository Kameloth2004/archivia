import unittest
from unittest.mock import patch
try:
    import numpy as np
except ImportError:
    np = None
from archivia import native_bridge as bridge

@unittest.skipIf(np is None,"NumPy unavailable")
class NativeBridgeTests(unittest.TestCase):
    def args(self):
        from archivia.restoration_band_correct_local import _axis_weights
        rng = np.random.default_rng(123)
        iy,wy = _axis_weights(0,128,0,128)
        ix,wx = _axis_weights(0,512,0,512)
        return (rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)),
                iy,ix,wy,wx,np.exp(2j*np.pi*np.arange(128)/23.45))

    def test_fallback(self):
        args = self.args()
        with patch.object(bridge,"_native",None):
            np.testing.assert_array_equal(bridge.wave(*args),
                                          bridge.wave(*args,backend="numpy"))
            with self.assertRaises(RuntimeError):
                bridge.wave(*args,backend="native")

    def test_native_parity(self):
        if not bridge.native_available():
            self.skipTest("Optional native extension not built")
        args = self.args()
        expected = bridge.wave(*args,backend="numpy")
        actual = bridge.wave(*args,backend="native")
        np.testing.assert_allclose(actual,expected,rtol=1e-12,atol=1e-12)
        np.testing.assert_allclose(bridge.wave(*args),expected,rtol=1e-12,atol=1e-12)
        self.assertEqual(actual.dtype,np.float64)

    def test_native_rejects_invalid_indices(self):
        if not bridge.native_available():
            self.skipTest("Optional native extension not built")
        args = list(self.args())
        args[1][0] = -1
        with self.assertRaises(ValueError):
            bridge.wave(*args,backend="native")
