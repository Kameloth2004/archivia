"""Compare the same observed periodic family before and after correction."""
from __future__ import annotations

import math

from .restoration_band_diagnostics import diagnose_horizontal_bands, _regional_profiles


def measure_band_residual(original, preview, *, period, strips=8,
                          protected_mask=None, min_period=3., max_period=128.):
    """Measure regional RMS Fourier amplitude on a fixed original family.

    Uses identical sampling, frequencies and regions in both images, even
    when the preview no longer passes the detection threshold. Negative
    reduction means amplification. This is not a measure of visual quality
    or proof that the remaining signal is damage.
    """
    import numpy as np

    if (not isinstance(original,np.ndarray) or not isinstance(preview,np.ndarray)
            or original.shape != preview.shape or preview.dtype != np.uint8):
        raise ValueError("Expected comparable uint8 images")
    if (isinstance(period,(bool,np.bool_)) or not isinstance(period,(int,float,np.integer,np.floating))
            or not math.isfinite(period) or not 3 <= period <= 256):
        raise ValueError("Invalid period")
    diagnosis = diagnose_horizontal_bands(original, strips=strips,
        excluded_mask=protected_mask, min_period=min_period,max_period=max_period)
    if original.ndim == 3 and original.shape[2] == 4:
        if not np.array_equal(original[:,:,3],preview[:,:,3]):
            raise ValueError("Alpha differs between images")
    matches = [c for c in diagnosis["candidates"]
               if abs(c["period"]-period) <= max(.15,.01*period)]
    if len(matches) != 1:
        raise ValueError("Selected period is not an unambiguous original candidate")
    candidate = matches[0]
    period = candidate["period"]
    orders = [1]+sorted({h["order"] for h in candidate["harmonics"]})
    orders = [order for order in orders if order/period < .5]
    # Keep candidate selection unchanged, but measure both images using
    # the same bounded mean to retain fractional quantized differences.
    a, ai = _regional_profiles(original,protected_mask,strips,bounded_mean=True)
    b, bi = _regional_profiles(preview,protected_mask,strips,bounded_mean=True)
    if ai != bi:
        raise ValueError("Sampling regions differ")
    selected = [ai.index(i) for i in candidate["strip_indices"]]
    n = original.shape[0]-1
    window = np.hanning(n)
    positions = np.arange(n)
    frequencies = np.asarray(orders)/period
    kernel = np.exp(-2j*np.pi*positions[:,None]*frequencies)
    response = np.expm1(2j*np.pi*frequencies)
    before = 2*((a[selected]*window) @ kernel)/window.sum()/response
    after = 2*((b[selected]*window) @ kernel)/window.sum()/response
    # Sum power across harmonics per region, then average across regions.
    before_region = np.sqrt(np.sum(np.abs(before)**2,axis=1)/2)
    after_region = np.sqrt(np.sum(np.abs(after)**2,axis=1)/2)
    before_rms = float(np.sqrt(np.mean(before_region**2)))
    after_rms = float(np.sqrt(np.mean(after_region**2)))
    reduction = None if before_rms < .5 else 100*(1-after_rms/before_rms)
    return dict(period=period, orders=orders, compared_strips=len(selected),
                total_strips=strips, before_rms=before_rms, after_rms=after_rms,
                reduction_percent=reduction,
                regions=[dict(strip_index=i,before_rms=float(x),after_rms=float(y))
                         for i,x,y in zip(candidate["strip_indices"],before_region,after_region)])
