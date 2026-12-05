"""TEST-ONLY: synthetic images, no personal media or file writes."""
import unittest

try:
    import numpy as np
except ImportError:
    np = None

from archivia.restoration import analyze_horizontal_bands, reduce_horizontal_bands


@unittest.skipIf(np is None, "Optional restoration dependency not installed")
class RestorationTests(unittest.TestCase):
    def test_known_bands(self):
        y = np.arange(96)
        clean = np.tile(np.linspace(70, 170, 64), (96, 1))
        dirty = np.rint(clean + 18 * np.sin(2 * np.pi * y[:, None] / 12)).astype(np.uint8)
        original = dirty.copy()
        result = reduce_horizontal_bands(dirty, period=12, strength=1)
        self.assertLess(np.mean(abs(result.astype(float) - clean)), 1)
        np.testing.assert_array_equal(dirty, original)
        self.assertEqual(result.shape, dirty.shape)
        self.assertEqual(result.dtype, dirty.dtype)

    def test_rgb_and_zero_strength(self):
        image = np.full((96, 64, 3), 120, dtype=np.uint8)
        result = reduce_horizontal_bands(image, period=12)
        np.testing.assert_array_equal(result, image)
        zero = reduce_horizontal_bands(image, period=12, strength=0)
        np.testing.assert_array_equal(zero, image)
        self.assertFalse(np.shares_memory(zero, image))

    def test_invalid_parameters(self):
        image = np.zeros((96, 64), dtype=np.uint8)
        for kwargs in ({"period": 2}, {"period": 40}, {"period": 12, "strength": 2},
                       {"period": 12, "harmonics": 0}, {"period": 12, "bandwidth": 0}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                reduce_horizontal_bands(image, **kwargs)
        with self.assertRaises(ValueError):
            reduce_horizontal_bands(image.astype(float), period=12)


    def test_detect_period(self):
        y = np.arange(192)
        clean = np.tile(np.linspace(70, 170, 80), (192, 1))
        dirty = np.rint(clean + 15 * np.sin(2 * np.pi * y[:, None] / 11.5)).astype(np.uint8)
        original = dirty.copy()
        candidates = analyze_horizontal_bands(dirty)
        self.assertTrue(candidates)
        self.assertAlmostEqual(candidates[0]["period"], 11.5, delta=0.5)
        np.testing.assert_array_equal(dirty, original)

    def test_no_bands_in_constant_or_gradient(self):
        constant = np.full((96, 64, 3), 120, dtype=np.uint8)
        gradient = np.tile(np.arange(96, dtype=np.uint8)[:, None], (1, 64))
        self.assertEqual(analyze_horizontal_bands(constant), [])
        self.assertEqual(analyze_horizontal_bands(gradient), [])

    def test_detection_validation(self):
        image = np.zeros((96, 64), dtype=np.uint8)
        for kwargs in ({"min_period": 2}, {"max_period": 2}, {"limit": 0}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                analyze_horizontal_bands(image, **kwargs)


try:
    import cv2
except ImportError:
    cv2 = None

from archivia.restoration import detect_dust, repair_masked_pixels


@unittest.skipIf(np is None or cv2 is None, "Optional restoration dependencies not installed")
class DustRepairTests(unittest.TestCase):
    def test_dark_and_bright_candidates(self):
        image = np.full((64, 64, 3), 120, dtype=np.uint8)
        image[12, 14] = 0
        image[40, 42] = 255
        original = image.copy()
        mask = detect_dust(image)
        self.assertEqual(int(mask.sum()), 2)
        self.assertTrue(mask[12, 14] and mask[40, 42])
        self.assertFalse(detect_dust(image, polarity="dark")[40, 42])
        self.assertFalse(detect_dust(image, polarity="bright")[12, 14])
        np.testing.assert_array_equal(image, original)

    def test_clean_image_and_long_line(self):
        image = np.full((64, 64), 120, dtype=np.uint8)
        self.assertFalse(detect_dust(image).any())
        image[20, 10:50] = 0
        self.assertFalse(detect_dust(image).any())

    def test_protected_pixels_and_outside_mask(self):
        image = np.full((64, 64, 3), 120, dtype=np.uint8)
        image[12, 14] = 0
        image[40, 42] = 255
        original = image.copy()
        protected = np.zeros((64, 64), dtype=bool)
        protected[40, 42] = True
        mask = detect_dust(image)
        allowed = mask & ~protected
        self.assertFalse(detect_dust(image, protected_mask=protected)[40, 42])
        for method in ("telea", "ns"):
            result = repair_masked_pixels(image, mask, protected_mask=protected, method=method)
            np.testing.assert_array_equal(result[~allowed], image[~allowed])
            self.assertLess(np.max(abs(result[12, 14].astype(int) - 120)), 10)
        np.testing.assert_array_equal(image, original)

    def test_empty_and_invalid_masks(self):
        image = np.full((64, 64), 120, dtype=np.uint8)
        mask = np.zeros(image.shape, dtype=bool)
        result = repair_masked_pixels(image, mask)
        np.testing.assert_array_equal(result, image)
        self.assertFalse(np.shares_memory(result, image))
        with self.assertRaises(ValueError):
            repair_masked_pixels(image, ~mask)
        with self.assertRaises(ValueError):
            repair_masked_pixels(image, mask.astype(np.uint8))
        with self.assertRaises(ValueError):
            detect_dust(image, threshold=0)


from archivia.restoration import detect_scratches


@unittest.skipIf(np is None or cv2 is None, "Optional restoration dependencies not installed")
class ScratchTests(unittest.TestCase):
    def test_orientations_and_polarity(self):
        for start, end in (((10, 20), (50, 20)), ((20, 10), (20, 50)),
                           ((10, 10), (50, 50))):
            for value, polarity in ((0, "dark"), (255, "bright")):
                with self.subTest(start=start, end=end, polarity=polarity):
                    image = np.full((64, 64), 120, dtype=np.uint8)
                    cv2.line(image, start, end, value, 1)
                    original = image.copy()
                    mask = detect_scratches(image, polarity=polarity)
                    np.testing.assert_array_equal(mask, image != 120)
                    opposite = "bright" if polarity == "dark" else "dark"
                    self.assertFalse(detect_scratches(image, polarity=opposite).any())
                    np.testing.assert_array_equal(image, original)

    def test_constant_and_compact_particle(self):
        image = np.full((64, 64), 120, dtype=np.uint8)
        self.assertFalse(detect_scratches(image).any())
        image[20:23, 20:23] = 255
        self.assertFalse(detect_scratches(image).any())

    def test_disconnected_segments_no_gap_filling(self):
        image = np.full((80, 80), 120, dtype=np.uint8)
        image[20, 10:30] = 255
        image[20, 35:55] = 255
        np.testing.assert_array_equal(detect_scratches(image), image != 120)

    def test_protection_and_repair(self):
        image = np.full((64, 64, 3), 120, dtype=np.uint8)
        image[20, 10:50] = 255
        original = image.copy()
        protected = np.zeros(image.shape[:2], dtype=bool)
        protected[20, 25:30] = True
        mask = detect_scratches(image, protected_mask=protected)
        self.assertFalse(mask[protected].any())
        self.assertTrue(mask[20, 15])
        result = repair_masked_pixels(image, mask, protected_mask=protected)
        np.testing.assert_array_equal(result[~mask], original[~mask])
        self.assertLess(np.max(abs(result[20, 15].astype(int) - 120)), 10)
        np.testing.assert_array_equal(image, original)

    def test_invalid_parameters(self):
        image = np.zeros((64, 64), dtype=np.uint8)
        for kwargs in ({"threshold": 0}, {"max_width": 8}, {"min_length": 2},
                       {"polarity": "invalid"}, {"protected_mask": np.zeros((2, 2), dtype=bool)}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                detect_scratches(image, **kwargs)


from archivia.restoration import correct_masked_stain


@unittest.skipIf(np is None or cv2 is None, "Optional restoration dependencies not installed")
class StainTests(unittest.TestCase):
    def setUp(self):
        self.image = np.full((80, 80, 3), (150, 140, 130), dtype=np.uint8)
        self.mask = np.zeros((80, 80), dtype=bool)
        self.mask[20:40, 20:40] = True
        self.reference = np.zeros_like(self.mask)
        self.reference[45:65, 45:65] = True
        self.image[self.mask] = (175, 130, 105)

    def test_chroma_improves_and_outside_unchanged(self):
        original = self.image.copy()
        result = correct_masked_stain(self.image, self.mask, reference_mask=self.reference, strength=1)
        before = cv2.cvtColor(original.astype(np.float32)/255, cv2.COLOR_RGB2LAB)
        after = cv2.cvtColor(result.astype(np.float32)/255, cv2.COLOR_RGB2LAB)
        target = before[50, 50, 1:]
        self.assertLess(np.linalg.norm(after[30, 30, 1:] - target),
                        np.linalg.norm(before[30, 30, 1:] - target) * 0.2)
        self.assertAlmostEqual(float(after[30, 30, 0]), float(before[30, 30, 0]), delta=1)
        np.testing.assert_array_equal(result[~self.mask], original[~self.mask])
        np.testing.assert_array_equal(self.image, original)

    def test_protection_and_zero_strength(self):
        protected = np.zeros_like(self.mask)
        protected[25:35, 25:35] = True
        result = correct_masked_stain(self.image, self.mask, reference_mask=self.reference,
                                      protected_mask=protected)
        np.testing.assert_array_equal(result[protected], self.image[protected])
        zero = correct_masked_stain(self.image, self.mask, reference_mask=self.reference, strength=0)
        np.testing.assert_array_equal(zero, self.image)
        self.assertFalse(np.shares_memory(zero, self.image))

    def test_feather_and_strength(self):
        full = correct_masked_stain(self.image, self.mask, reference_mask=self.reference, strength=1)
        half = correct_masked_stain(self.image, self.mask, reference_mask=self.reference, strength=0.5)
        change = lambda result, y, x: np.linalg.norm(result[y,x].astype(float)-self.image[y,x])
        self.assertLess(change(full,20,25), change(full,30,30))
        self.assertLess(change(half,30,30), change(full,30,30))

    def test_invalid_selections(self):
        for mask, ref in ((self.mask, self.mask), (self.mask, np.zeros_like(self.mask)),
                          (self.mask.astype(np.uint8), self.reference),
                          (~self.reference, self.reference)):
            with self.subTest(), self.assertRaises(ValueError):
                correct_masked_stain(self.image, mask, reference_mask=ref)
        with self.assertRaises(ValueError):
            correct_masked_stain(self.image[:,:,0], self.mask, reference_mask=self.reference)


from archivia.restoration import adjust_color, white_balance_reference


@unittest.skipIf(np is None or cv2 is None, "Optional restoration dependencies not installed")
class ColorTests(unittest.TestCase):
    def setUp(self):
        self.image = np.full((32, 32, 3), (150, 130, 110), dtype=np.uint8)
        self.mask = np.zeros((32, 32), dtype=bool)
        self.mask[8:24, 8:24] = True

    def test_neutral_and_source_unchanged(self):
        original = self.image.copy()
        result = adjust_color(self.image)
        np.testing.assert_array_equal(result, original)
        self.assertFalse(np.shares_memory(result, self.image))
        adjust_color(self.image, temperature=0.4, tint=-0.2)
        np.testing.assert_array_equal(self.image, original)

    def test_temperature_and_tint_direction(self):
        lab = lambda im: cv2.cvtColor(im.astype(np.float32)/255, cv2.COLOR_RGB2LAB)[16,16]
        before = lab(self.image)
        warmer = lab(adjust_color(self.image, temperature=0.4))
        greener = lab(adjust_color(self.image, tint=-0.4))
        self.assertGreater(warmer[2], before[2]+5)
        self.assertLess(greener[1], before[1]-5)
        self.assertAlmostEqual(float(warmer[0]), float(before[0]), delta=1)

    def test_desaturation_and_hue(self):
        gray = adjust_color(self.image, saturation=0)
        self.assertLessEqual(int(np.ptp(gray[16,16])), 2)
        rotated = adjust_color(self.image, hue=90)
        self.assertFalse(np.array_equal(rotated, self.image))

    def test_selection_and_protection(self):
        protected = np.zeros_like(self.mask)
        protected[12:16,12:16] = True
        effective = self.mask & ~protected
        for result in (adjust_color(self.image, temperature=0.5, mask=self.mask,
                                    protected_mask=protected),
                       white_balance_reference(self.image, self.mask, strength=1,
                                               mask=self.mask, protected_mask=protected)):
            np.testing.assert_array_equal(result[~effective], self.image[~effective])
            self.assertTrue(np.any(result[effective] != self.image[effective]))
            self.assertEqual(result.dtype, np.uint8)
            self.assertEqual(result.shape, self.image.shape)

    def test_white_balance_reference(self):
        full = white_balance_reference(self.image, self.mask, strength=1)
        half = white_balance_reference(self.image, self.mask, strength=0.5)
        zero = white_balance_reference(self.image, self.mask, strength=0)
        self.assertLessEqual(int(np.ptp(full[16,16])), 2)
        self.assertLess(int(np.ptp(half[16,16])), int(np.ptp(self.image[16,16])))
        np.testing.assert_array_equal(zero, self.image)

    def test_invalid_parameters_and_reference(self):
        for kwargs in ({"temperature": 2}, {"tint": -2}, {"saturation": -1},
                       {"hue": 181}, {"temperature": float("nan")},
                       {"mask": self.mask.astype(np.uint8)}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                adjust_color(self.image, **kwargs)
        with self.assertRaises(ValueError):
            white_balance_reference(self.image, np.zeros_like(self.mask))
        with self.assertRaises(ValueError):
            white_balance_reference(np.full_like(self.image, 255), self.mask)
        with self.assertRaises(ValueError):
            white_balance_reference(self.image, self.mask, strength=2)


from archivia.restoration import adjust_tone


@unittest.skipIf(np is None or cv2 is None, "Optional restoration dependencies not installed")
class ToneTests(unittest.TestCase):
    def setUp(self):
        self.image = np.tile(np.arange(256, dtype=np.uint8), (16, 1))

    def test_neutral_and_input_unchanged(self):
        original = self.image.copy()
        result = adjust_tone(self.image)
        np.testing.assert_array_equal(result, original)
        self.assertFalse(np.shares_memory(result, self.image))
        adjust_tone(self.image, brightness=0.2, gamma=1.1)
        np.testing.assert_array_equal(self.image, original)

    def test_brightness_and_contrast(self):
        self.assertGreater(adjust_tone(self.image, brightness=0.3)[0,128], 128)
        self.assertLess(adjust_tone(self.image, brightness=-0.3)[0,128], 128)
        result = adjust_tone(self.image, contrast=1.3)
        self.assertLess(result[0,48], 48)
        self.assertGreater(result[0,200], 200)

    def test_exposure_linear_and_gamma(self):
        brighter = adjust_tone(self.image, exposure=1)
        self.assertAlmostEqual(int(brighter[0,128]), 176, delta=2)
        self.assertLess(adjust_tone(self.image, exposure=-1)[0,128], 128)
        self.assertGreater(adjust_tone(self.image, gamma=2)[0,128], 128)
        self.assertLess(adjust_tone(self.image, gamma=0.5)[0,128], 128)

    def test_shadows_and_highlights(self):
        lifted = adjust_tone(self.image, shadows=0.5)
        self.assertGreater(lifted[0,48], 48)
        self.assertAlmostEqual(int(lifted[0,220]), 220, delta=1)
        highlights = adjust_tone(self.image, highlights=-0.5)
        self.assertLess(highlights[0,220], 220)
        self.assertAlmostEqual(int(highlights[0,48]), 48, delta=1)
        for result in (lifted, highlights):
            self.assertEqual(int(result[0,0]), 0)
            self.assertEqual(int(result[0,255]), 255)

    def test_rgb_selection_and_protection(self):
        image = np.full((32,32,3), (120,100,80), dtype=np.uint8)
        mask = np.zeros(image.shape[:2], dtype=bool)
        mask[5:25,5:25] = True
        protected = np.zeros_like(mask)
        protected[12:18,12:18] = True
        result = adjust_tone(image, brightness=0.4, mask=mask, protected_mask=protected)
        effective = mask & ~protected
        np.testing.assert_array_equal(result[~effective], image[~effective])
        self.assertTrue(np.any(result[effective] != image[effective]))
        self.assertEqual(result.shape, image.shape)
        self.assertEqual(result.dtype, np.uint8)

    def test_invalid_parameters(self):
        for kwargs in ({"brightness": 2}, {"contrast": 0}, {"exposure": 4},
                       {"gamma": 0}, {"shadows": -2}, {"highlights": float("nan")},
                       {"mask": np.zeros((2,2), dtype=bool)},
                       {"protected_mask": np.zeros(self.image.shape, dtype=np.uint8)}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                adjust_tone(self.image, **kwargs)


from archivia.restoration import reduce_noise


@unittest.skipIf(np is None or cv2 is None, "Optional restoration dependencies not installed")
class NoiseTests(unittest.TestCase):
    def setUp(self):
        rng = np.random.default_rng(123)
        self.clean = np.full((64, 64), 120, dtype=np.uint8)
        self.noisy = np.clip(self.clean.astype(float) + rng.normal(0, 5, self.clean.shape), 0, 255).astype(np.uint8)

    def test_reduces_noise_and_keeps_input(self):
        original = self.noisy.copy()
        result = reduce_noise(self.noisy, strength=1, luminance=12)
        self.assertLess(result.std(), original.std() * 0.7)
        np.testing.assert_array_equal(self.noisy, original)
        self.assertEqual(result.dtype, np.uint8)
        self.assertEqual(result.shape, original.shape)

    def test_zero_and_disabled_channels(self):
        rgb = np.repeat(self.noisy[:, :, None], 3, axis=2)
        for result in (reduce_noise(rgb, strength=0),
                       reduce_noise(rgb, luminance=0, chroma=0),
                       reduce_noise(self.noisy, luminance=0)):
            source = rgb if result.ndim == 3 else self.noisy
            np.testing.assert_array_equal(result, source)
            self.assertFalse(np.shares_memory(result, source))

    def test_detail_protection(self):
        image = self.noisy.copy()
        image[:, 32:] = np.minimum(image[:, 32:].astype(int) + 80, 255)
        plain = reduce_noise(image, strength=1, luminance=20, preserve_detail=0)
        protected = reduce_noise(image, strength=1, luminance=20, preserve_detail=1)
        region = np.s_[:, 30:34]
        difference = lambda value: np.abs(value[region].astype(float) - image[region]).mean()
        self.assertLessEqual(difference(protected), difference(plain))

    def test_rgb_selection_and_protection(self):
        rgb = np.repeat(self.noisy[:, :, None], 3, axis=2)
        rgb[:, :, 0] = np.clip(rgb[:, :, 0].astype(int) + 20, 0, 255)
        mask = np.zeros(rgb.shape[:2], dtype=bool)
        mask[8:56, 8:56] = True
        protected = np.zeros_like(mask)
        protected[24:40, 24:40] = True
        result = reduce_noise(rgb, strength=1, luminance=12, mask=mask, protected_mask=protected)
        effective = mask & ~protected
        np.testing.assert_array_equal(result[~effective], rgb[~effective])
        self.assertTrue(np.any(result[effective] != rgb[effective]))
        self.assertEqual(result.dtype, rgb.dtype)
        self.assertEqual(result.shape, rgb.shape)

    def test_invalid_parameters(self):
        for kwargs in ({"strength": -1}, {"luminance": 21}, {"chroma": -1},
                       {"preserve_detail": 2}, {"strength": float("nan")},
                       {"mask": np.zeros((2, 2), dtype=bool)},
                       {"protected_mask": np.zeros(self.noisy.shape, dtype=np.uint8)}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                reduce_noise(self.noisy, **kwargs)
