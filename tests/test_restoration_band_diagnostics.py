"""Synthetic CPU fixtures for periodic-pattern diagnostics."""
import unittest

from archivia.restoration_band_diagnostics import diagnose_horizontal_bands

try:
    import numpy as np
except ImportError:
    np = None


@unittest.skipIf(np is None, "Optional NumPy unavailable")
class BandDiagnosticTests(unittest.TestCase):
    def setUp(self):
        self.y = np.arange(360)[:,None]
        self.x = np.arange(192)[None,:]
        self.clean = 85+.08*self.y+.15*self.x

    def image(self, artifact=0):
        return np.clip(np.rint(self.clean+artifact),0,255).astype(np.uint8)

    def wave(self, period=23.7):
        return np.sin(2*np.pi*self.y/period)

    def test_fractional_period_and_variable_amplitude(self):
        image = self.image((3+15*self.x/192)*self.wave())
        original = image.copy()
        report = diagnose_horizontal_bands(image)
        self.assertEqual(report['status'],'candidate')
        candidate = report['candidates'][0]
        self.assertAlmostEqual(candidate['period'],23.7,delta=.3)
        self.assertEqual(candidate['support_fraction'],1.)
        self.assertGreater(candidate['phase_coherence'],.95)
        np.testing.assert_array_equal(image,original)

    def test_narrow_bands_group_harmonics(self):
        report = diagnose_horizontal_bands(self.image(24*(self.y%24<2)))
        self.assertEqual(report['status'],'candidate')
        candidate = report['candidates'][0]
        self.assertAlmostEqual(candidate['period'],24,delta=.4)
        self.assertIn(2,[h['order'] for h in candidate['harmonics']])
        self.assertIn(3,[h['order'] for h in candidate['harmonics']])

    def test_width_and_polarity_of_narrow_bands(self):
        for width in (2,4,6):
            for polarity, name in ((1,"bright"),(-1,"dark")):
                with self.subTest(width=width,polarity=name):
                    image = self.image(polarity*24*(self.y%24<width))
                    candidate = diagnose_horizontal_bands(image)["candidates"][0]
                    self.assertAlmostEqual(candidate["profile_width_px"],width,delta=1.)
                    self.assertEqual(candidate["profile_polarity"],name)
                    self.assertGreater(candidate["profile_resolution_px"],0)

    def test_width_not_inferred_for_sinusoid_or_symmetric_bands(self):
        for artifact in (18*self.wave(24), 24*(self.y%24<12)):
            with self.subTest():
                candidate = diagnose_horizontal_bands(self.image(artifact))["candidates"][0]
                self.assertIsNone(candidate["profile_width_px"])
                self.assertIsNone(candidate["profile_polarity"])
                self.assertIsNone(candidate["profile_resolution_px"])

    def test_two_independent_periods(self):
        report = diagnose_horizontal_bands(self.image(12*self.wave()+7*self.wave(15.2)))
        self.assertEqual(report['status'],'review')
        periods = [c['period'] for c in report['candidates']]
        for expected in (23.7,15.2):
            self.assertTrue(any(abs(p-expected)<.4 for p in periods))

    def test_constant_gradient_single_edge_and_vertical_detail(self):
        for image in (np.full((360,192),120,dtype=np.uint8),self.image(),
                      self.image(25*(self.y>180)),self.image(20*(self.x%12<4))):
            with self.subTest():
                report = diagnose_horizontal_bands(image)
                self.assertEqual(report['status'],'none')
                self.assertEqual(report['candidates'],[])

    def test_local_pattern_and_inconsistent_phase(self):
        for artifact in (12*self.wave()*(self.x<48),
                12*np.sin(2*np.pi*self.y/23.7+np.pi*(self.x>=96))):
            with self.subTest():
                report = diagnose_horizontal_bands(self.image(artifact))
                self.assertNotEqual(report['status'],'candidate')
                self.assertEqual(report['candidates'],[])

    def test_rgb_rgba_and_excluded_regions(self):
        gray = self.image(12*self.wave())
        rgb = np.repeat(gray[:,:,None],3,axis=2)
        alpha = np.full(gray.shape,255,dtype=np.uint8)
        alpha[:,:24] = 0
        rgba = np.dstack((rgb,alpha))
        rgba[:,:24,:3] = np.repeat(self.image(30*self.wave(11))[:,:24,None],3,axis=2)
        excluded = np.zeros(gray.shape,dtype=bool)
        excluded[:,24:48] = True
        original,mask_copy = rgba.copy(),excluded.copy()
        report = diagnose_horizontal_bands(rgba,excluded_mask=excluded)
        self.assertEqual(report['usable_strips'],6)
        self.assertEqual(report['status'],'candidate')
        candidate = report['candidates'][0]
        self.assertAlmostEqual(candidate['period'],23.7,delta=.3)
        self.assertEqual(candidate['strip_indices'],list(range(2,8)))
        self.assertEqual(candidate['support_fraction'],.75)
        np.testing.assert_array_equal(rgba,original)
        np.testing.assert_array_equal(excluded,mask_copy)
        excluded[:,:120] = True
        self.assertEqual(diagnose_horizontal_bands(rgba,excluded_mask=excluded)['status'],
                         'insufficient_context')

    def test_sparse_exclusion(self):
        image = self.image(12*self.wave())
        excluded = np.zeros(image.shape,dtype=bool)
        excluded[100:105] = True
        report = diagnose_horizontal_bands(image,excluded_mask=excluded)
        self.assertEqual(report['usable_strips'],8)
        self.assertAlmostEqual(report['candidates'][0]['period'],23.7,delta=.3)

    def test_no_evidence_and_insufficient_context(self):
        rng = np.random.default_rng(20261205)
        noise = rng.integers(80,160,size=(360,192),dtype=np.uint8)
        self.assertEqual(diagnose_horizontal_bands(noise)['candidates'],[])
        for image in (np.zeros((20,192),dtype=np.uint8),np.zeros((360,32),dtype=np.uint8),
                      np.zeros((360,192,4),dtype=np.uint8)):
            self.assertEqual(diagnose_horizontal_bands(image)['status'],'insufficient_context')

    def test_validation(self):
        image = self.image()
        for options in (dict(min_period=2),dict(max_period=257),dict(strips=3),
                        dict(strips=True),dict(excluded_mask=image),
                        dict(excluded_mask=np.zeros((2,2),dtype=bool))):
            with self.subTest(options=options),self.assertRaises(ValueError):
                diagnose_horizontal_bands(image,**options)
        for invalid in (image.astype(float),np.zeros((2,2,2),dtype=np.uint8),
                        np.zeros((0,64),dtype=np.uint8)):
            with self.assertRaises(ValueError):
                diagnose_horizontal_bands(invalid)
