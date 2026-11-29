"""Restauracao fotografica local, sem I/O ou dependencias obrigatorias."""
from __future__ import annotations

import math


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
