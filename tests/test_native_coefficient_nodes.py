"""Tests of isolated native coefficient generation."""
import unittest
from unittest.mock import patch
try:
    import numpy as np
except ImportError:
    np = None
from archivia import native_bridge as bridge


@unittest.skipIf(np is None,"NumPy unavailable")
class NativeCoefficientTests(unittest.TestCase):
    def test_fallback_and_validation(self):
        v = np.ones((2,3),dtype=np.complex128)
        a = np.ones(v.shape,dtype=bool)
        with patch.object(bridge,"_native",None):
            np.testing.assert_array_equal(bridge.coefficient_nodes(v,a,backend="auto"),
                                          bridge.coefficient_nodes(v,a))
            with self.assertRaises(RuntimeError):
                bridge.coefficient_nodes(v,a,backend="native")
        for values,active in ((v.real,a),(v,a[:1]),(v,a.astype(int)),(v[:0],a[:0])):
            with self.assertRaises(ValueError):
                bridge.coefficient_nodes(values,active)
        with self.assertRaises(ValueError):
            bridge.coefficient_nodes(v,a,backend="invalid")

    def test_exact_parity(self):
        if not bridge.coefficient_nodes_available():
            self.skipTest("Rebuild native extension with coefficient nodes")
        rng = np.random.default_rng(314)
        for rows,cols in ((1,1),(1,8),(8,1),(4,8),(8,8),(8,16)):
            raw = rng.normal(size=(rows,2*cols))+1j*rng.normal(size=(rows,2*cols))
            v = raw[:,::2]
            for a in (np.ones(v.shape,dtype=bool),np.zeros(v.shape,dtype=bool),
                      rng.random((rows,2*cols))[:,::2]>.25):
                with self.subTest(shape=v.shape,active=int(a.sum())):
                    before,mask = v.copy(),a.copy()
                    expected = bridge.coefficient_nodes(v,a,backend="numpy")
                    actual = bridge.coefficient_nodes(v,a,backend="native")
                    self.assertEqual(actual.shape,(2*rows+1,2*cols+1))
                    self.assertEqual(actual.dtype,np.complex128)
                    np.testing.assert_array_equal(actual,expected)
                    np.testing.assert_array_equal(v,before)
                    np.testing.assert_array_equal(a,mask)

    def test_inactive_shared_boundaries(self):
        if not bridge.coefficient_nodes_available():
            self.skipTest("Rebuild native extension with coefficient nodes")
        v = np.array([[1+2j,3+4j],[5+6j,7+8j]],dtype=np.complex128)
        a = np.ones((2,2),dtype=bool)
        full = bridge.coefficient_nodes(v,a,backend="native")
        self.assertEqual(full[2,2],4+5j)
        a[0,0] = False
        result = bridge.coefficient_nodes(v,a,backend="native")
        np.testing.assert_array_equal(result[:3,:3],np.zeros((3,3)))
        self.assertEqual(result[3,3],7+8j)
