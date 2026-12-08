import unittest
from unittest.mock import patch
try:
    import numpy as np
except ImportError:
    np = None
from archivia import native_bridge as bridge

@unittest.skipIf(np is None,"NumPy unavailable")
class NativeProfilesTests(unittest.TestCase):
    def fixture(self):
        rng = np.random.default_rng(314)
        image = rng.integers(0,256,(165,95,4),dtype=np.uint8)
        image[:,:,3] = 255
        image[20:22,10:30,3] = 0
        mask = rng.random(image.shape[:2])<.08
        mask[80,:] = True
        return image,mask

    def test_fallback_and_validation(self):
        image,mask = self.fixture()
        with patch.object(bridge,"_native",None):
            a = bridge.extract_profiles(image,mask,backend="auto")
            b = bridge.extract_profiles(image,mask,backend="numpy")
            for name in b:
                np.testing.assert_array_equal(a[name],b[name])
            with self.assertRaises(RuntimeError):
                bridge.extract_profiles(image,mask,backend="native")
        for block,excluded in ((image.astype(float),mask),(image,mask[:1]),
                               (image,mask.astype(np.uint8)),(image[:1],None)):
            with self.assertRaises(ValueError):
                bridge.extract_profiles(block,excluded)

    def test_native_profiles_close(self):
        if not bridge.profiles_available():
            self.skipTest("Native profiles extension not rebuilt")
        image,mask = self.fixture()
        for block,excluded in ((image,mask),(image[:,:,:3],mask),
                               (image[:,:,0],mask),(image[:,::2],mask[:,::2]),
                               (image,None),(image[:,:96-1],None)):
            with self.subTest(shape=block.shape,masked=excluded is not None):
                before = block.copy()
                saved_mask = None if excluded is None else excluded.copy()
                a = bridge.extract_profiles(block,excluded,backend="numpy")
                b = bridge.extract_profiles(block,excluded,backend="native")
                self.assertIsNotNone(a)
                self.assertIsNotNone(b)
                self.assertEqual(a.keys(),b.keys())
                for name in a:
                    self.assertEqual(b[name].dtype,np.float64)
                    np.testing.assert_allclose(a[name],b[name],rtol=0,atol=1e-4)
                np.testing.assert_array_equal(block,before)
                if excluded is not None:
                    np.testing.assert_array_equal(excluded,saved_mask)

    def test_insufficient_context_and_constant(self):
        if not bridge.profiles_available():
            self.skipTest("Native profiles extension not rebuilt")
        image = np.full((160,48),120,dtype=np.uint8)
        for backend in ("numpy","native"):
            self.assertIsNone(bridge.extract_profiles(image,np.ones(image.shape,dtype=bool),backend=backend))
            self.assertIsNone(bridge.extract_profiles(image[:,:3],backend=backend))
            np.testing.assert_array_equal(bridge.extract_profiles(image,backend=backend)["luma"],np.zeros(159))

    def test_accumulation_strategies(self):
        if not bridge.profiles_available() or getattr(bridge._native,"profiles_api_version",0)<2:
            self.skipTest("Rebuild native profiles API v2")
        rng = np.random.default_rng(42)
        image = rng.integers(0,256,(170,760,4),dtype=np.uint8)
        image[:,:,3] = 255
        mask = rng.random(image.shape[:2])<.1
        mask[80,:] = True
        reference = bridge.extract_profiles(image,mask,backend="numpy")
        original = image.copy()
        for strategy in ("sequential","pairwise","float64"):
            with self.subTest(strategy=strategy):
                result = bridge.extract_profiles(image,mask,backend="native",accumulation=strategy)
                self.assertEqual(result.keys(),reference.keys())
                for name in reference:
                    np.testing.assert_allclose(result[name],reference[name],rtol=0,atol=1e-4)
                np.testing.assert_array_equal(image,original)
        with self.assertRaises(ValueError):
            bridge.extract_profiles(image,mask,backend="native",accumulation="invalid")
