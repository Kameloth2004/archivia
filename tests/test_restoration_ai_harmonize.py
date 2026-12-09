"""CPU-only tests for local Lab harmonization; no models or downloads."""
import unittest
from unittest.mock import patch

from archivia.restoration_ai_harmonize import harmonize_local

try:
    import numpy as np
    import cv2
except ImportError:
    np = None


@unittest.skipIf(np is None, "Optional restoration dependencies unavailable")
class HarmonizationTests(unittest.TestCase):
    def setUp(self):
        self.source = np.full((48, 64, 3), (122, 113, 105), dtype=np.uint8)
        self.mask = np.zeros(self.source.shape[:2], dtype=bool)
        self.mask[20:24, 28:32] = True
        self.neural = self.source.copy()
        self.neural[self.mask] = (151, 126, 99)

    def lab(self, image):
        return cv2.cvtColor(image.astype(np.float32)/255, cv2.COLOR_RGB2Lab)

    def test_corrects_cast_and_preserves_input_and_exterior(self):
        original = self.source.copy()
        mask = self.mask.copy()
        self.neural[0, 0] = 255  # Unauthorized output must not leak.
        before = self.neural.copy()
        result, stats = harmonize_local(self.source, self.neural, self.mask,
                                        strength=100)
        source_lab = self.lab(self.source)[self.mask]
        delta_before = np.linalg.norm(self.lab(self.neural)[self.mask]-source_lab)
        delta_after = np.linalg.norm(self.lab(result)[self.mask]-source_lab)
        self.assertLess(delta_after, delta_before*.5)
        np.testing.assert_array_equal(result[~self.mask], original[~self.mask])
        np.testing.assert_array_equal(self.source, original)
        np.testing.assert_array_equal(self.neural, before)
        np.testing.assert_array_equal(self.mask, mask)
        self.assertEqual(stats, dict(harmonized_regions=1, harmonization_skipped=0))

    def test_strength_zero_and_disabled_channels(self):
        for options in (dict(strength=0), dict(luminosity=False, chroma=False)):
            with self.subTest(options=options):
                result, stats = harmonize_local(self.source, self.neural,
                                                self.mask, **options)
                np.testing.assert_array_equal(result, self.neural)
                self.assertEqual(stats["harmonized_regions"], 0)
        partial, _ = harmonize_local(self.source, self.neural, self.mask, strength=40)
        full, _ = harmonize_local(self.source, self.neural, self.mask, strength=100)
        def error(image):
            return np.linalg.norm(self.lab(image)[self.mask]-self.lab(self.source)[self.mask])
        self.assertGreater(error(partial), error(full))
        self.assertLess(error(partial), error(self.neural))

    def test_luminance_and_chroma_independent(self):
        before = self.lab(self.neural)[self.mask].mean(axis=0)
        ref = self.lab(self.source)[self.mask].mean(axis=0)
        for luminance in (True, False):
            with self.subTest(luminance=luminance):
                out, _ = harmonize_local(self.source, self.neural, self.mask,
                    strength=100, luminosity=luminance, chroma=not luminance)
                after = self.lab(out)[self.mask].mean(axis=0)
                changed = slice(0,1) if luminance else slice(1,3)
                fixed = slice(1,3) if luminance else slice(0,1)
                self.assertLess(np.linalg.norm(after[changed]-ref[changed]),
                                np.linalg.norm(before[changed]-ref[changed]))
                # RGB quantization and Lab round trip can move fixed channels slightly.
                np.testing.assert_allclose(after[fixed], before[fixed], atol=1.0)

    def test_alpha_and_transparent_pixels(self):
        alpha = np.full(self.mask.shape, 173, dtype=np.uint8)
        alpha[20,28] = 0
        source = np.dstack((self.source, alpha))
        neural = np.dstack((self.neural, np.full_like(alpha, 255)))
        out, _ = harmonize_local(source, neural, self.mask)
        np.testing.assert_array_equal(out[:,:,3], alpha)
        np.testing.assert_array_equal(out[20,28], source[20,28])
        np.testing.assert_array_equal(out[~self.mask], source[~self.mask])

    def test_reference_exclusion_and_no_context(self):
        excluded = ~self.mask
        out, stats = harmonize_local(self.source, self.neural, self.mask,
                                     reference_excluded=excluded)
        np.testing.assert_array_equal(out, self.neural)
        self.assertEqual(stats["harmonization_skipped"], 1)
        np.testing.assert_array_equal(excluded, ~self.mask)

    def test_exclusion_prevents_biased_reference(self):
        source = self.source.copy()
        source[12:32,20:40] = (165,140,110)
        source[20:24,28:32] = self.source[self.mask].reshape(4,4,3)
        excluded = np.zeros_like(self.mask)
        excluded[12:32,20:40] = True
        out, stats = harmonize_local(source, self.neural, self.mask,
                                     radius=16, strength=100,
                                     reference_excluded=excluded)
        self.assertEqual(stats["harmonized_regions"],1)
        reference = self.lab(self.source)[self.mask]
        self.assertLess(np.linalg.norm(self.lab(out)[self.mask]-reference),
                        np.linalg.norm(self.lab(self.neural)[self.mask]-reference)*.5)
        np.testing.assert_array_equal(out[~self.mask],source[~self.mask])

    def test_separate_regions_and_texture(self):
        mask = self.mask.copy()
        mask[4:8,4:8] = True
        source = self.source.copy()
        source[:15,:15] = (75,85,96)
        neural = source.copy()
        neural[self.mask] = (151,126,99)
        neural[4:8,4:8] = (95,103,110)
        neural[21,29] = (166,141,114)
        out, stats = harmonize_local(source, neural, mask, strength=100)
        self.assertEqual(stats["harmonized_regions"], 2)
        self.assertGreater(float(self.lab(out)[21,29,0]-self.lab(out)[20,28,0]), 2)
        for region in (self.mask, mask & ~self.mask):
            ref = self.lab(source)[region]
            self.assertLess(np.linalg.norm(self.lab(out)[region]-ref),
                            np.linalg.norm(self.lab(neural)[region]-ref))

    def test_large_component_and_budget_preserve_raw(self):
        for name, value in (("MAX_COMPONENT_PIXELS", 1), ("MAX_REFERENCE_WORK", 1)):
            with self.subTest(limit=name), patch(
                    "archivia.restoration_ai_harmonize."+name, value):
                out, stats = harmonize_local(self.source,self.neural,self.mask)
                np.testing.assert_array_equal(out,self.neural)
                self.assertEqual(stats["harmonization_skipped"],1)

    def test_fragmentation_guard_precedes_component_statistics(self):
        source = np.full((130,130,3), 110, dtype=np.uint8)
        mask = np.zeros(source.shape[:2],dtype=bool)
        mask[::2,::2] = True  # 4225 independent 8-connected regions.
        neural = source.copy()
        neural[mask] = 140
        with patch("cv2.connectedComponentsWithStats",
                   side_effect=AssertionError("stats must not be allocated")):
            out, stats = harmonize_local(source,neural,mask)
        np.testing.assert_array_equal(out,neural)
        self.assertEqual(stats,dict(harmonized_regions=0,harmonization_skipped=4225))

    def test_empty_and_edge_mask(self):
        empty = np.zeros_like(self.mask)
        out, stats = harmonize_local(self.source,self.neural,empty)
        np.testing.assert_array_equal(out,self.source)
        self.assertEqual(stats["harmonized_regions"],0)
        edge = empty.copy()
        edge[:2,:2] = True
        neural = self.source.copy()
        neural[edge] = (150,125,100)
        out, stats = harmonize_local(self.source,neural,edge)
        self.assertEqual(stats["harmonized_regions"],1)
        np.testing.assert_array_equal(out[~edge],self.source[~edge])

    def test_invalid_inputs(self):
        for options in (dict(strength=-1),dict(strength=True),dict(radius=33),
                        dict(radius=0),dict(chroma=1),
                        dict(reference_excluded=self.mask.astype(np.uint8))):
            with self.subTest(options=options), self.assertRaises(ValueError):
                harmonize_local(self.source,self.neural,self.mask,**options)
        for source,neural,mask in (
            (self.source.astype(float),self.neural,self.mask),
            (self.source,self.neural[:-1],self.mask),
            (self.source,self.neural,self.mask.astype(np.uint8)),
            (self.source,self.neural,self.mask[:-1])):
            with self.assertRaises(ValueError):
                harmonize_local(source,neural,mask)
