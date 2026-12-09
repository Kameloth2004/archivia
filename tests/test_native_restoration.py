"""End-to-end backend parity on synthetic images."""
import unittest
from unittest.mock import patch
try:
    import numpy as np
except ImportError:
    np = None
from archivia import native_bridge
from archivia.restoration_band_correct_local import preview_local_band_correction
from archivia.restoration_band_correct_profile import preview_periodic_profile_correction

@unittest.skipIf(np is None,"NumPy unavailable")
class NativeRestorationTests(unittest.TestCase):
    def fixture(self):
        y,x = np.arange(768)[:,None],np.arange(256)[None,:]
        phase = 2*np.pi*y/24
        base = 110+.02*y+.03*x+8*np.sin(phase)+5*np.cos(3*phase)
        gray = np.rint(base).astype(np.uint8)
        alpha = np.full_like(gray,255)
        alpha[40:48,40:48] = 0
        image = np.dstack((gray+np.rint(3*np.sin(phase)).astype(np.int16),
                          gray,gray-2,alpha)).astype(np.uint8)
        protected = np.zeros(gray.shape,dtype=bool)
        protected[80:88,80:88] = True
        return image,protected

    def cases(self):
        return [(preview_local_band_correction,{"refine_persistent":True,"strength_percent":50}),
                (preview_periodic_profile_correction,{"mode":"full","strength_percent":100}),
                (preview_periodic_profile_correction,{"mode":"remaining","strength_percent":75})]

    def test_fallback_and_forced_unavailable(self):
        image,mask = self.fixture()
        with patch.object(native_bridge,"_native",None):
            for fn,opts in self.cases():
                with self.subTest(fn=fn.__name__,opts=opts):
                    kw = dict(period=24,protected_mask=mask,max_rows=4,**opts)
                    actual,report = fn(image,**kw)
                    expected,reference = fn(image,backend="numpy",**kw)
                    np.testing.assert_array_equal(actual,expected)
                    self.assertEqual(report,reference)
                    self.assertEqual(report["backend"],"numpy")
                    with self.assertRaises(RuntimeError):
                        fn(image,backend="native",**kw)
                    with self.assertRaises(ValueError):
                        fn(image,backend="invalid",**kw)

    def test_native_final_pixels_and_reports(self):
        if not native_bridge.native_available():
            self.skipTest("Native extension unavailable")
        image,mask = self.fixture()
        source = image.copy()
        selection = np.ones(mask.shape,dtype=bool)
        selection[:,240:] = False
        for fn,opts in self.cases():
            with self.subTest(fn=fn.__name__,opts=opts):
                kw = dict(period=24,protected_mask=mask,selection_mask=selection,max_rows=4,**opts)
                expected,reference = fn(image,backend="numpy",**kw)
                actual,report = fn(image,backend="native",**kw)
                self.assertEqual(reference["status"],"preview_ready")
                self.assertEqual(report["status"],"preview_ready")
                self.assertGreater(report["changed_pixels"],0)
                self.assertEqual(report.pop("backend"),"native")
                self.assertEqual(reference.pop("backend"),"numpy")
                np.testing.assert_array_equal(actual,expected)
                self.assertEqual(report,reference)
                np.testing.assert_array_equal(actual[mask|~selection|(image[:,:,3]==0)],
                                              image[mask|~selection|(image[:,:,3]==0)])
                np.testing.assert_array_equal(actual[:,:,3],image[:,:,3])
                np.testing.assert_array_equal(image,source)


    def test_coefficient_kernel_dispatch_in_restoration(self):
        if not native_bridge.coefficient_nodes_available():
            self.skipTest("Native coefficient kernel unavailable")
        image,mask = self.fixture()
        native = native_bridge._native
        for fn,opts in self.cases():
            with self.subTest(fn=fn.__name__,opts=opts):
                kw = dict(period=24,protected_mask=mask,max_rows=4,**opts)
                with patch.object(native,"coefficient_nodes",wraps=native.coefficient_nodes) as kernel:
                    expected,reference = fn(image,backend="numpy",**kw)
                    kernel.assert_not_called()
                    actual,report = fn(image,backend="native",**kw)
                    self.assertGreater(kernel.call_count,0)
                np.testing.assert_array_equal(actual,expected)
                self.assertEqual({k:v for k,v in report.items() if k!="backend"},
                                 {k:v for k,v in reference.items() if k!="backend"})

    def test_coefficient_fallback_with_older_binary(self):
        values = np.arange(12,dtype=np.complex128).reshape(3,4)
        active = np.ones(values.shape,dtype=bool)
        active[1,1] = False
        from types import SimpleNamespace
        with patch.object(native_bridge,"_native",SimpleNamespace(api_version=1)):
            actual = native_bridge.restoration_coefficient_nodes(values,active,backend="native")
            expected = native_bridge.restoration_coefficient_nodes(values,active,backend="numpy")
            np.testing.assert_array_equal(actual,expected)


    def test_wave_batch_integrated_parity_and_legacy(self):
        if not native_bridge.wave_batch_available():
            self.skipTest("Native wave batch unavailable")
        image,mask = self.fixture()
        original = image.copy()
        selection = np.ones(mask.shape,dtype=bool)
        selection[:,240:] = False
        for fn,opts in self.cases():
            with self.subTest(fn=fn.__name__,opts=opts):
                kw = dict(period=24,protected_mask=mask,selection_mask=selection,max_rows=4,**opts)
                with patch.object(native_bridge,"wave_batch_available",return_value=False):
                    legacy,reference = fn(image,backend="native",**kw)
                with patch.object(native_bridge._native,"wave_batch",
                                  wraps=native_bridge._native.wave_batch) as kernel:
                    actual,report = fn(image,backend="native",**kw)
                    self.assertGreater(kernel.call_count,0)
                    expected,numpy_report = fn(image,backend="numpy",**kw)
                    self.assertEqual(report["status"],"preview_ready")
                np.testing.assert_array_equal(actual,legacy)
                self.assertEqual(report,reference)
                np.testing.assert_array_equal(actual,expected)
                self.assertEqual({k:v for k,v in report.items() if k!="backend"},
                                 {k:v for k,v in numpy_report.items() if k!="backend"})
                np.testing.assert_array_equal(actual[mask|~selection|(image[:,:,3]==0)],
                                              image[mask|~selection|(image[:,:,3]==0)])
                np.testing.assert_array_equal(actual[:,:,3],image[:,:,3])
                np.testing.assert_array_equal(image,original)
