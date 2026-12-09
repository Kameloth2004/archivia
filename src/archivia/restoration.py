"""Restauracao fotografica local, sem I/O ou dependencias obrigatorias."""
from __future__ import annotations

import math

# Public filter API; implementations remain in their dedicated module.
from .restoration_band_correction import preview_horizontal_bands
from .restoration_detail import (adjust_levels, adjust_curves, sharpen_detail,
                                 local_contrast, selective_blur, correct_uneven_lighting,
                                 reduce_grain, correct_blur, convert_monochrome)


def reduce_horizontal_bands(image, *, period: float, strength: float = 0.75,
                            harmonics: int = 1, bandwidth: float = 1.0):
    """Return a new uint8 RGB or grayscale array with selected bands reduced.

    period: pixels between lines; bandwidth: half-width in FFT bins.
    Estimates a shared row-wise additive artifact, not missing facial detail.
    No automatic frequency selection, resizing or generative reconstruction.
    """
    import numpy as np

    if not isinstance(image, np.ndarray) or image.dtype != np.uint8:
        raise ValueError("Expected uint8 numpy array")
    if image.ndim not in (2, 3) or (image.ndim == 3 and image.shape[2] != 3):
        raise ValueError("Expected grayscale or RGB image")
    h, w = image.shape[:2]
    if h < 8 or w < 3:
        raise ValueError("Image too small")
    if not math.isfinite(period) or not 2 < period <= h / 3:
        raise ValueError("Period must exceed 2 pixels and fit at least three cycles")
    if not math.isfinite(strength) or not 0 <= strength <= 1:
        raise ValueError("Strength must be between 0 and 1")
    if not isinstance(harmonics, int) or isinstance(harmonics, bool) or not 1 <= harmonics <= 8:
        raise ValueError("Harmonics must be an integer from 1 to 8")
    if not math.isfinite(bandwidth) or not 0.5 <= bandwidth <= 2:
        raise ValueError("Bandwidth must be between 0.5 and 2 FFT bins")
    if strength == 0:
        return image.copy()

    # Robust horizontal profile, separately for each color channel.
    profile = np.median(image, axis=1)
    spectrum = np.fft.rfft(profile, axis=0)
    bins = np.arange(spectrum.shape[0])
    mask = np.zeros(bins.shape, dtype=bool)
    for k in range(1, harmonics + 1):
        center = h * k / period
        if center >= h / 2:
            break
        mask |= np.abs(bins - center) <= bandwidth
    mask[0] = False
    if h % 2 == 0:
        mask[-1] = False
    spectrum[~mask] = 0
    correction = np.fft.irfft(spectrum, n=h, axis=0)
    corrected = image.astype(np.float32) - strength * correction[:, None, ...]
    return np.clip(np.rint(corrected), 0, 255).astype(np.uint8)


def analyze_horizontal_bands(image, *, min_period: float = 3.0,
                             max_period: float = 32.0, limit: int = 5):
    """Suggest periodic row artifacts; scores are spectral ratios, not probabilities.

    Requires explicit review before filtering. No I/O, mutation or automatic repair.
    """
    import numpy as np

    if not isinstance(image, np.ndarray) or image.dtype != np.uint8:
        raise ValueError("Expected uint8 numpy array")
    if image.ndim not in (2, 3) or (image.ndim == 3 and image.shape[2] != 3):
        raise ValueError("Expected grayscale or RGB image")
    h, w = image.shape[:2]
    if h < 12 or w < 3:
        raise ValueError("Image too small for analysis")
    if not (math.isfinite(min_period) and math.isfinite(max_period)
            and 2 < min_period <= max_period):
        raise ValueError("Invalid period range")
    if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 20:
        raise ValueError("Limit must be an integer from 1 to 20")
    # Difference removes DC and suppresses slow illumination changes.
    profile = np.median(image, axis=1).astype(float)
    if profile.ndim == 1:
        profile = profile[:, None]
    delta = np.diff(profile, axis=0)
    delta -= delta.mean(axis=0)
    n = len(delta)
    window = np.hanning(n)
    power = np.mean(abs(np.fft.rfft(delta * window[:, None], axis=0)) ** 2, axis=1)
    candidates = []
    for k in range(3, len(power) - 1):
        period = n / k
        if not min_period <= period <= min(max_period, h / 3):
            continue
        if not (power[k] > power[k - 1] and power[k] >= power[k + 1]):
            continue
        neighbors = np.concatenate((power[max(1, k - 8):max(1, k - 2)],
                                    power[k + 3:k + 9]))
        if not len(neighbors):
            continue
        background = float(np.median(neighbors))
        ratio = float(power[k] / max(background, 1e-9))
        amplitude = float(2 * np.sqrt(power[k]) / window.sum()
                          / (2 * np.sin(np.pi * k / n)))
        if ratio < 8 or amplitude < 1.0:
            continue
        # Quadratic interpolation of log power for sub-bin period estimation.
        left, mid, right = np.log(np.maximum(power[k-1:k+2], 1e-12))
        curvature = left - 2 * mid + right
        offset = float(np.clip(0.5 * (left - right) / curvature, -0.5, 0.5)) if curvature < 0 else 0.0
        refined = n / (k + offset)
        if min_period <= refined <= min(max_period, h / 3):
            candidates.append({"period": float(refined), "spectral_ratio": ratio,
                               "amplitude": amplitude})
    candidates.sort(key=lambda item: item["amplitude"], reverse=True)
    return candidates[:limit]


def _validate_repair_image(image):
    import numpy as np
    if not isinstance(image, np.ndarray) or image.dtype != np.uint8:
        raise ValueError("Expected uint8 numpy array")
    if image.ndim not in (2, 3) or (image.ndim == 3 and image.shape[2] != 3):
        raise ValueError("Expected grayscale or RGB image")
    if min(image.shape[:2]) < 7:
        raise ValueError("Image too small")


def detect_dust(image, *, threshold: int = 35, max_area: int = 16,
                polarity: str = "both", protected_mask=None):
    """Return a boolean candidate mask for small isolated contrast outliers.

    Candidates are not proven damage: legitimate details may be selected.
    Review the mask before applying repair. True in protected_mask forbids repair.
    """
    import cv2
    import numpy as np

    _validate_repair_image(image)
    if type(threshold) is not int or not 1 <= threshold <= 255:
        raise ValueError("Threshold must be an integer from 1 to 255")
    if type(max_area) is not int or not 1 <= max_area <= 100:
        raise ValueError("Max area must be an integer from 1 to 100")
    if polarity not in ("both", "dark", "bright"):
        raise ValueError("Invalid polarity")
    if protected_mask is not None:
        if (not isinstance(protected_mask, np.ndarray)
                or protected_mask.dtype != np.bool_
                or protected_mask.shape != image.shape[:2]):
            raise ValueError("Expected boolean protected mask matching image")
    gray = image if image.ndim == 2 else cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
    background = cv2.medianBlur(gray, 5)
    residual = gray.astype(np.int16) - background.astype(np.int16)
    result = np.zeros(gray.shape, dtype=bool)
    for sign in ((-1, 1) if polarity == "both" else ((-1,) if polarity == "dark" else (1,))):
        binary = (sign * residual >= threshold).astype(np.uint8)
        count, labels, stats, _ = cv2.connectedComponentsWithStats(binary, connectivity=8)
        keep = np.zeros(count, dtype=bool)
        for index in range(1, count):
            x, y, w, h, area = stats[index]
            if (area <= max_area and max(w, h) <= 2 * min(w, h) + 1
                    and x > 0 and y > 0 and x + w < gray.shape[1]
                    and y + h < gray.shape[0]):
                keep[index] = True
        result |= keep[labels]
    if protected_mask is not None:
        result &= ~protected_mask
    return result


def repair_masked_pixels(image, mask, *, radius: float = 3.0,
                         method: str = "telea", protected_mask=None):
    """Return a repaired copy; every pixel outside the effective mask is identical."""
    import cv2
    import numpy as np

    _validate_repair_image(image)
    if not isinstance(mask, np.ndarray) or mask.dtype != np.bool_ or mask.shape != image.shape[:2]:
        raise ValueError("Expected boolean mask matching image")
    if not math.isfinite(radius) or not 1 <= radius <= 10:
        raise ValueError("Radius must be between 1 and 10")
    if method not in ("telea", "ns"):
        raise ValueError("Invalid inpainting method")
    effective = mask.copy()
    if protected_mask is not None:
        if (not isinstance(protected_mask, np.ndarray)
                or protected_mask.dtype != np.bool_
                or protected_mask.shape != image.shape[:2]):
            raise ValueError("Expected boolean protected mask matching image")
        effective &= ~protected_mask
    result = image.copy()
    if not effective.any():
        return result
    if effective.mean() > 0.10:
        raise ValueError("Repair mask exceeds 10 percent of image; review required")
    flag = cv2.INPAINT_TELEA if method == "telea" else cv2.INPAINT_NS
    repaired = cv2.inpaint(image, effective.astype(np.uint8) * 255, radius, flag)
    result[effective] = repaired[effective]
    return result


def detect_scratches(image, *, threshold: int = 35, min_length: int = 12,
                     max_width: int = 3, polarity: str = "both",
                     protected_mask=None):
    """Suggest elongated contrast outliers; never repair or infer facial damage.

    Length and width are approximate rotated pixel extents. Disconnected
    segments are assessed independently, never joined across intact pixels.
    """
    import cv2
    import numpy as np

    _validate_repair_image(image)
    if type(threshold) is not int or not 1 <= threshold <= 255:
        raise ValueError("Threshold must be an integer from 1 to 255")
    if type(max_width) is not int or not 1 <= max_width <= 7:
        raise ValueError("Max width must be an integer from 1 to 7")
    if type(min_length) is not int or not 4 * max_width <= min_length <= 10000:
        raise ValueError("Min length must be at least four times max width")
    if polarity not in ("both", "dark", "bright"):
        raise ValueError("Invalid polarity")
    if protected_mask is not None:
        if (not isinstance(protected_mask, np.ndarray)
                or protected_mask.dtype != np.bool_
                or protected_mask.shape != image.shape[:2]):
            raise ValueError("Expected boolean protected mask matching image")
    gray = image if image.ndim == 2 else cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (2 * max_width + 3,) * 2)
    result = np.zeros(gray.shape, dtype=bool)
    operations = {"bright": cv2.MORPH_TOPHAT, "dark": cv2.MORPH_BLACKHAT}
    for kind in (("bright", "dark") if polarity == "both" else (polarity,)):
        response = cv2.morphologyEx(gray, operations[kind], kernel)
        binary = (response >= threshold).astype(np.uint8)
        count, labels, stats, _ = cv2.connectedComponentsWithStats(binary, connectivity=8)
        keep = np.zeros(count, dtype=bool)
        for index in range(1, count):
            x, y, w, h, area = map(int, stats[index])
            if area < min_length // 2 or max(w, h) < min_length / 2:
                continue
            if min(x, y) == 0 or x + w == gray.shape[1] or y + h == gray.shape[0]:
                continue
            yy, xx = np.nonzero(labels[y:y+h, x:x+w] == index)
            points = np.column_stack((xx, yy)).astype(np.float32)
            _, sides, _ = cv2.minAreaRect(points)
            length, width = max(sides) + 1, min(sides) + 1
            if length >= min_length and width <= max_width + 0.5 and length / width >= 4:
                keep[index] = True
        result |= keep[labels]
    if protected_mask is not None:
        result &= ~protected_mask
    return result


def correct_masked_stain(image, mask, *, reference_mask, strength: float = 0.5,
                         max_shift: float = 40.0, protected_mask=None):
    """Correct a selected color cast using an explicitly selected clean reference.

    Estimate a robust Lab chroma offset only; preserve Lab lightness before
    RGB conversion. No texture synthesis or automatic stain classification.
    Reference must depict comparable material/skin under comparable lighting.
    """
    import cv2
    import numpy as np

    _validate_repair_image(image)
    if image.ndim != 3:
        raise ValueError("Stain chroma correction requires RGB")
    for name, value in (("mask", mask), ("reference_mask", reference_mask)):
        if not isinstance(value, np.ndarray) or value.dtype != np.bool_ or value.shape != image.shape[:2]:
            raise ValueError("Expected boolean " + name + " matching image")
    if not math.isfinite(strength) or not 0 <= strength <= 1:
        raise ValueError("Strength must be between 0 and 1")
    if not math.isfinite(max_shift) or not 0 < max_shift <= 80:
        raise ValueError("Max shift must be between 0 and 80 Lab units")
    if (mask & reference_mask).any():
        raise ValueError("Reference must not overlap stain selection")
    effective = mask.copy()
    if protected_mask is not None:
        if (not isinstance(protected_mask, np.ndarray)
                or protected_mask.dtype != np.bool_
                or protected_mask.shape != image.shape[:2]):
            raise ValueError("Expected boolean protected mask matching image")
        effective &= ~protected_mask
    result = image.copy()
    if not effective.any() or strength == 0:
        return result
    if effective.mean() > 0.10:
        raise ValueError("Stain mask exceeds 10 percent of image; review required")
    if reference_mask.sum() < 16 or effective.sum() < 16:
        raise ValueError("At least 16 pixels required in selection and reference")
    lab = cv2.cvtColor(image.astype(np.float32) / 255.0, cv2.COLOR_RGB2LAB)
    chroma = lab[:, :, 1:]
    offset = np.median(chroma[reference_mask], axis=0) - np.median(chroma[effective], axis=0)
    magnitude = float(np.linalg.norm(offset))
    if magnitude == 0:
        return result
    offset *= min(1.0, max_shift / magnitude) * strength
    # Feather inside selection only, including at image boundaries.
    padded = np.pad(effective.astype(np.uint8), 1)
    distance = cv2.distanceTransform(padded, cv2.DIST_L2, 5)[1:-1, 1:-1]
    weights = np.minimum(distance / 3.0, 1.0)
    chroma[effective] += weights[effective, None] * offset
    rgb = cv2.cvtColor(lab, cv2.COLOR_LAB2RGB)
    corrected = np.clip(np.rint(rgb * 255), 0, 255).astype(np.uint8)
    result[effective] = corrected[effective]
    return result


def _validate_color_image(image):
    _validate_repair_image(image)
    if image.ndim != 3:
        raise ValueError("Color adjustment requires RGB")


def _color_selection(image, mask=None, protected_mask=None):
    import numpy as np
    _validate_color_image(image)
    effective = np.ones(image.shape[:2], dtype=bool)
    for name, value in (("mask", mask), ("protected_mask", protected_mask)):
        if value is not None:
            if not isinstance(value, np.ndarray) or value.dtype != np.bool_ or value.shape != effective.shape:
                raise ValueError("Expected boolean " + name + " matching image")
            effective &= value if name == "mask" else ~value
    return effective


def adjust_color(image, *, temperature: float = 0.0, tint: float = 0.0,
                 saturation: float = 1.0, hue: float = 0.0,
                 mask=None, protected_mask=None):
    """Manual color adjustment in Lab. Temperature/tint are relative, not Kelvin.

    Temperature shifts b* toward yellow; tint shifts a* toward magenta.
    Hue is degrees in the Lab chroma plane, saturation a chroma multiplier.
    All defaults are neutral. Outside the effective selection bytes stay equal.
    """
    import cv2
    import numpy as np
    effective = _color_selection(image, mask, protected_mask)
    for name, value, lower, upper in (
        ("temperature", temperature, -1, 1), ("tint", tint, -1, 1),
        ("saturation", saturation, 0, 2), ("hue", hue, -180, 180)
    ):
        if not math.isfinite(value) or not lower <= value <= upper:
            raise ValueError("Invalid " + name)
    result = image.copy()
    if not effective.any() or (temperature == tint == hue == 0 and saturation == 1):
        return result
    lab = cv2.cvtColor(image.astype(np.float32) / 255.0, cv2.COLOR_RGB2LAB)
    chroma = lab[:, :, 1:][effective]
    angle = math.radians(hue)
    cos, sin = math.cos(angle), math.sin(angle)
    a, b = chroma[:, 0].copy(), chroma[:, 1].copy()
    chroma[:, 0] = saturation * (a * cos - b * sin) + 25 * tint
    chroma[:, 1] = saturation * (a * sin + b * cos) + 25 * temperature
    lab[:, :, 1:][effective] = chroma
    rgb = cv2.cvtColor(lab, cv2.COLOR_LAB2RGB)
    result[effective] = np.clip(np.rint(rgb[effective] * 255), 0, 255).astype(np.uint8)
    return result


def white_balance_reference(image, reference_mask, *, strength: float = 0.5,
                            mask=None, protected_mask=None):
    """Neutralize a user-selected neutral reference using bounded linear RGB gains.

    Reference should be gray/white, not clipped, under representative lighting.
    No automatic selection or claim of recovering original colors.
    """
    import numpy as np
    effective = _color_selection(image, mask, protected_mask)
    if not isinstance(reference_mask, np.ndarray) or reference_mask.dtype != np.bool_ or reference_mask.shape != effective.shape:
        raise ValueError("Expected boolean reference mask matching image")
    if not math.isfinite(strength) or not 0 <= strength <= 1:
        raise ValueError("Strength must be between 0 and 1")
    samples = image[reference_mask]
    samples = samples[((samples > 8) & (samples < 247)).all(axis=1)]
    if len(samples) < 16:
        raise ValueError("At least 16 non-clipped reference pixels required")
    result = image.copy()
    if strength == 0 or not effective.any():
        return result

    def linearize(values):
        v = values.astype(np.float32) / 255
        return np.where(v <= 0.04045, v / 12.92, ((v + 0.055) / 1.055) ** 2.4)

    ref = np.median(linearize(samples), axis=0)
    target = float(ref @ np.array([0.2126, 0.7152, 0.0722]))
    gains = 1 + strength * (np.clip(target / ref, 0.5, 2.0) - 1)
    v = np.clip(linearize(image[effective]) * gains, 0, 1)
    srgb = np.where(v <= 0.0031308, 12.92 * v, 1.055 * v ** (1 / 2.4) - 0.055)
    result[effective] = np.clip(np.rint(srgb * 255), 0, 255).astype(np.uint8)
    return result


def adjust_tone(image, *, brightness: float = 0.0, contrast: float = 1.0,
                exposure: float = 0.0, gamma: float = 1.0,
                shadows: float = 0.0, highlights: float = 0.0,
                mask=None, protected_mask=None):
    """Adjust tone in memory, accepting uint8 RGB or grayscale.

    Exposure is in EV on linear sRGB; remaining controls act on perceptual
    Lab lightness (grayscale uses the same Lab conversion).
    Positive shadows/highlights lift the respective tonal range.
    Neutral defaults return an exact copy; only selected pixels are replaced.
    Strong adjustments may clip colors or lose tonal detail.
    """
    import cv2
    import numpy as np

    _validate_repair_image(image)
    effective = np.ones(image.shape[:2], dtype=bool)
    for name, value in (("mask", mask), ("protected_mask", protected_mask)):
        if value is not None:
            if not isinstance(value, np.ndarray) or value.dtype != np.bool_ or value.shape != effective.shape:
                raise ValueError("Expected boolean " + name + " matching image")
            effective &= value if name == "mask" else ~value
    for name, value, lower, upper in (
        ("brightness", brightness, -1, 1), ("contrast", contrast, 0.5, 2),
        ("exposure", exposure, -3, 3), ("gamma", gamma, 0.25, 4),
        ("shadows", shadows, -1, 1), ("highlights", highlights, -1, 1),
    ):
        if not math.isfinite(value) or not lower <= value <= upper:
            raise ValueError("Invalid " + name)
    result = image.copy()
    if not effective.any() or (brightness == exposure == shadows == highlights == 0
                              and contrast == gamma == 1):
        return result

    rgb = (image if image.ndim == 3 else np.repeat(image[:, :, None], 3, axis=2))
    rgb = rgb.astype(np.float32) / 255
    if exposure != 0:
        linear = np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)
        linear = np.clip(linear * (2 ** exposure), 0, 1)
        rgb = np.where(linear <= 0.0031308, 12.92 * linear,
                       1.055 * linear ** (1 / 2.4) - 0.055).astype(np.float32)
    if brightness != 0 or contrast != 1 or gamma != 1 or shadows != 0 or highlights != 0:
        lab = cv2.cvtColor(rgb, cv2.COLOR_RGB2LAB)
        tone = lab[:, :, 0] / 100
        tone = np.clip((tone - 0.5) * contrast + 0.5 + 0.25 * brightness, 0, 1)
        tone = tone ** (1 / gamma)
        # Smooth, disjoint ranges; preserve the black and white endpoints.
        shadow_weight = np.maximum(1 - 2 * tone, 0)
        highlight_weight = np.maximum(2 * tone - 1, 0)
        tone += 2 * tone * (1 - tone) * (shadows * shadow_weight + highlights * highlight_weight)
        lab[:, :, 0] = np.clip(tone, 0, 1) * 100
        rgb = cv2.cvtColor(lab, cv2.COLOR_LAB2RGB)
    adjusted = np.clip(np.rint(rgb * 255), 0, 255).astype(np.uint8)
    if image.ndim == 2:
        adjusted = cv2.cvtColor(adjusted, cv2.COLOR_RGB2GRAY)
    result[effective] = adjusted[effective]
    return result


def reduce_noise(image, *, strength: float = 0.35, luminance: float = 6.0,
                 chroma: float = 8.0, preserve_detail: float = 0.75,
                 mask=None, protected_mask=None):
    """Conservative CPU non-local means denoising of uint8 RGB or grayscale.

    Luminance and chroma are OpenCV filter strengths, not percentages.
    Strong local gradients reduce the blend when preserve_detail is enabled.
    Grain and subtle texture may still be attenuated; review the preview.
    """
    import cv2
    import numpy as np

    _validate_repair_image(image)
    effective = np.ones(image.shape[:2], dtype=bool)
    for name, value in (("mask", mask), ("protected_mask", protected_mask)):
        if value is not None:
            if not isinstance(value, np.ndarray) or value.dtype != np.bool_ or value.shape != effective.shape:
                raise ValueError("Expected boolean " + name + " matching image")
            effective &= value if name == "mask" else ~value
    for name, value, lower, upper in (
        ("strength", strength, 0, 1), ("luminance", luminance, 0, 20),
        ("chroma", chroma, 0, 20), ("preserve_detail", preserve_detail, 0, 1),
    ):
        if not math.isfinite(value) or not lower <= value <= upper:
            raise ValueError("Invalid " + name)
    result = image.copy()
    if not effective.any() or strength == 0 or (luminance == 0 and (image.ndim == 2 or chroma == 0)):
        return result

    def filtered(channel, amount):
        if amount == 0:
            return channel
        return cv2.fastNlMeansDenoising(channel, None, float(amount), 7, 21)

    if image.ndim == 2:
        candidate = filtered(image, luminance)
        gray = image
    else:
        lab = cv2.cvtColor(image, cv2.COLOR_RGB2LAB)
        for index, amount in enumerate((luminance, chroma, chroma)):
            lab[:, :, index] = filtered(lab[:, :, index], amount)
        candidate = cv2.cvtColor(lab, cv2.COLOR_LAB2RGB)
        gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
    smooth = cv2.GaussianBlur(gray.astype(np.float32), (3, 3), 0)
    gx = cv2.Sobel(smooth, cv2.CV_32F, 1, 0, ksize=3, scale=0.125)
    gy = cv2.Sobel(smooth, cv2.CV_32F, 0, 1, ksize=3, scale=0.125)
    edges = np.clip(cv2.magnitude(gx, gy) / 24.0, 0, 1)
    weights = strength * (1 - preserve_detail * edges)
    weights = weights[effective]
    if image.ndim == 3:
        weights = weights[:, None]
    original = image[effective].astype(np.float32)
    blended = original + weights * (candidate[effective].astype(np.float32) - original)
    result[effective] = np.clip(np.rint(blended), 0, 255).astype(np.uint8)
    return result


def reduce_residual_bands(image, *, radius: int = 4, threshold: float = 4.0,
                          strength: float = 0.75, max_shift: float = 30.0,
                          protected_mask=None):
    """Subtract robust row residuals relative to a local median baseline.

    Assumes additive, approximately horizontal, narrow artifacts. No fixed
    period needed. Genuine horizontal detail may also be affected.
    """
    import numpy as np
    _validate_repair_image(image)
    h, w = image.shape[:2]
    if type(radius) is not int or not 2 <= radius <= min(32, (h-1)//2):
        raise ValueError("Invalid radius")
    for name, value, low, high in (("threshold", threshold, 0, 100),
                                   ("strength", strength, 0, 1),
                                   ("max_shift", max_shift, 1, 100)):
        if not math.isfinite(value) or not low <= value <= high:
            raise ValueError("Invalid " + name)
    if protected_mask is not None:
        if not isinstance(protected_mask, np.ndarray) or protected_mask.dtype != np.bool_ or protected_mask.shape != (h,w):
            raise ValueError("Expected boolean protected mask")
    result = image.copy()
    if strength == 0:
        return result
    profile = np.median(image, axis=1).astype(np.float32)
    padding = ((radius, radius),) + ((0,0),)*(profile.ndim-1)
    padded = np.pad(profile, padding, mode="edge")
    windows = np.lib.stride_tricks.sliding_window_view(padded, 2*radius+1, axis=0)
    residual = profile - np.median(windows, axis=-1)
    residual = np.where(np.abs(residual) >= threshold, residual, 0)
    residual = np.clip(residual, -max_shift, max_shift)
    adjusted = np.clip(np.rint(image.astype(np.float32) - strength*residual[:,None,...]), 0, 255).astype(np.uint8)
    if protected_mask is None:
        return adjusted
    result[~protected_mask] = adjusted[~protected_mask]
    return result


def interpolate_horizontal_damage(image, mask, *, strength: float = 1.0,
                                  max_width: int = 4, protected_mask=None):
    """Interpolate only bounded vertical runs of explicitly selected pixels.

    Skip runs wider than max_width, runs touching top/bottom, or runs with
    protected pixels inside them. Both endpoints must be unmasked.
    """
    import numpy as np
    _validate_repair_image(image)
    h, w = image.shape[:2]
    if not isinstance(mask, np.ndarray) or mask.dtype != np.bool_ or mask.shape != (h,w):
        raise ValueError("Expected boolean mask")
    if type(max_width) is not int or not 1 <= max_width <= 12:
        raise ValueError("Invalid max_width")
    if not math.isfinite(strength) or not 0 <= strength <= 1:
        raise ValueError("Invalid strength")
    if protected_mask is not None:
        if not isinstance(protected_mask, np.ndarray) or protected_mask.dtype != np.bool_ or protected_mask.shape != (h,w):
            raise ValueError("Expected boolean protected mask")
    if mask.mean() > 0.10:
        raise ValueError("Repair mask exceeds 10 percent of image; review required")
    result = image.copy()
    if strength == 0:
        return result
    for x in np.flatnonzero(mask.any(axis=0)):
        transitions = np.flatnonzero(np.diff(np.r_[False, mask[:,x], False]))
        for start, end in zip(transitions[::2], transitions[1::2]):
            length = end-start
            if start == 0 or end == h or length > max_width:
                continue
            if protected_mask is not None and protected_mask[start:end,x].any():
                continue
            top = image[start-1,x].astype(np.float32)
            bottom = image[end,x].astype(np.float32)
            weights = np.arange(1,length+1,dtype=np.float32)/(length+1)
            if image.ndim == 3:
                weights = weights[:,None]
            estimate = top + weights*(bottom-top)
            original = image[start:end,x].astype(np.float32)
            result[start:end,x] = np.clip(np.rint(original + strength*(estimate-original)),0,255).astype(np.uint8)
    return result
