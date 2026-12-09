"""Synthetic photometric evidence, not correction or physical identification."""
import json
import unittest
try:
    import numpy as np
except ImportError:
    np = None
from archivia.restoration_band_photometric import diagnose_photometric_bands


@unittest.skipIf(np is None,"Optional NumPy unavailable")
class PhotometricTests(unittest.TestCase):
    def fixture(self,model,period=23.45):
        # Each horizontal half contains three separate tone levels.
        base = np.tile(np.repeat([48.,120.,205.],16),2)[None,:]
        angle = 2*np.pi*np.arange(480)[:,None]/period
        offset = 6*np.cos(angle) if model in ("additive","hybrid") else 0
        gain = .065*np.sin(angle) if model in ("multiplicative","hybrid") else 0
        return np.rint(base*(1+gain)+offset+np.zeros_like(angle)).astype(np.uint8)

    def diagnose(self,image,**kwargs):
        options = dict(period=23.45,columns=1,max_rows=1)
        options.update(kwargs)
        return diagnose_photometric_bands(image,**options)

    def test_known_models_fractional_period(self):
        for model in ("additive","multiplicative","hybrid"):
            with self.subTest(model=model):
                image = self.fixture(model)
                before = image.copy()
                report = self.diagnose(image)
                self.assertEqual(report["status"],"review_required")
                self.assertEqual(report["cells"][0]["model"],model)
                self.assertLess(report["cells"][0]["validation_rms"][model],.5)
                np.testing.assert_array_equal(image,before)
                json.dumps(report,allow_nan=False)

    def test_no_damage_and_uniform_tone(self):
        clean = self.fixture("none")
        self.assertEqual(self.diagnose(clean)["supported_cells"],0)
        self.assertEqual(self.diagnose(self.fixture("additive")[:,16:32].repeat(6,axis=1))["supported_cells"],0)

    def test_opposite_phase_halves(self):
        image = self.fixture("additive",24)
        image[:,48:] = np.roll(image[:,48:],12,axis=0)
        self.assertEqual(self.diagnose(image,period=24)["supported_cells"],0)

    def test_mask_alpha_and_input_preservation(self):
        gray = self.fixture("hybrid")
        alpha = np.full_like(gray,255)
        alpha[:,48:] = 0
        image = np.dstack((gray,gray,gray,alpha))
        before = image.copy()
        mask = np.zeros(gray.shape,dtype=bool)
        mask[:,0:16] = True
        mask_before = mask.copy()
        self.assertEqual(self.diagnose(image,excluded_mask=mask)["supported_cells"],0)
        np.testing.assert_array_equal(image,before)
        np.testing.assert_array_equal(mask,mask_before)
        self.assertEqual(self.diagnose(gray,excluded_mask=np.ones_like(mask))["supported_cells"],0)

    def test_small_and_invalid(self):
        image = self.fixture("additive")
        self.assertEqual(self.diagnose(image[:24])["status"],"insufficient_context")
        for opts in (dict(period=True),dict(period=float("nan")),dict(period=3),
                     dict(columns=0),dict(excluded_mask=image)):
            with self.subTest(opts=opts),self.assertRaises(ValueError):
                self.diagnose(image,**opts)
