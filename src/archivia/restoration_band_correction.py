"""Conservative regional correction of a reviewed horizontal periodic pattern."""
from __future__ import annotations

import math

from .restoration_band_diagnostics import diagnose_horizontal_bands, _regional_profiles


def _interpolate_coefficients(values, supported, edges, width):
    """Interpolate within supported runs; taper to zero at internal boundaries."""
    import numpy as np

    output = np.zeros(width, dtype=np.complex128)
    centers = (edges[:-1] + edges[1:] - 1) / 2
    transitions = np.flatnonzero(np.diff(np.r_[False, supported, False]))
    for start, stop in zip(transitions[::2], transitions[1::2]):
        left, right = edges[start], edges[stop]
        xp = np.r_[left, centers[start:stop], right-1]
        fp = np.r_[values[start] if start == 0 else 0j,
                   values[start:stop], values[stop-1] if stop == len(values) else 0j]
        x = np.arange(left,right)
        output[left:right] = np.interp(x,xp,fp.real)+1j*np.interp(x,xp,fp.imag)
    return output


def correct_horizontal_bands(image, *, period, strength=.75, max_shift=25.,
                             strips=8, max_harmonics=8, protected_mask=None,
                             min_period=3., max_period=128.):
    """Return (new image, report) after explicit selection of a detected period.

    Revalidate the candidate on the current pixels; refuse unsupported periods.
    Fit only observed frequencies, use independent regional amplitudes, and
    subtract a shared RGB offset limited by the available channel headroom.
    Does not infer missing details or guarantee that a periodic pattern is damage.
    """
    import numpy as np

    for value, low, high, name in ((period,3.,256.,"period"),
            (strength,0.,1.,"strength"),(max_shift,1.,100.,"max_shift")):
        if isinstance(value,(bool,np.bool_)) or not isinstance(value,(int,float,np.integer,np.floating)) or not math.isfinite(value) or not low <= value <= high:
            raise ValueError("Invalid " + name)
    if type(max_harmonics) is not int or not 1 <= max_harmonics <= 8:
        raise ValueError("Expected 1 to 8 harmonics")
    diagnosis = diagnose_horizontal_bands(image, min_period=min_period, max_period=max_period,
                                          strips=strips, excluded_mask=protected_mask)
    matches = [c for c in diagnosis["candidates"] if abs(c["period"]-period) <= max(.15,.01*period)]
    if len(matches) != 1:
        raise ValueError("Selected period is not an unambiguous current candidate")
    candidate = matches[0]
    h,w = image.shape[:2]
    period = candidate["period"]
    result = image.copy()
    report = dict(period=period, support_fraction=candidate["support_fraction"],
                  orders=[], changed_pixels=0, max_applied_shift=0, profile_polarity=None)
    if strength == 0:
        return result,report
    profiles, indices = _regional_profiles(image,protected_mask,strips)
    n = h-1
    window = np.hanning(n)
    weighted = profiles*window
    positions = np.arange(n)
    edges = np.linspace(0,w,strips+1,dtype=int)
    selected = np.asarray([i in candidate["strip_indices"] for i in indices])
    orders = [1]+sorted({item["order"] for item in candidate["harmonics"]
                        if item["order"] <= max_harmonics})
    columns, frequencies = [], []
    for order in orders:
        frequency = order/period
        if frequency >= .5:
            continue
        coeff = (weighted @ np.exp(-2j*np.pi*frequency*positions))
        coeff = 2*coeff/window.sum()/np.expm1(2j*np.pi*frequency)
        good = selected & (np.abs(coeff) >= 1.)
        phases = coeff[good]/np.maximum(np.abs(coeff[good]),1e-12)
        center = phases.mean() if len(phases) else 0j
        aligned = good & (np.abs(np.angle(coeff*np.exp(-1j*np.angle(center)))) <= np.pi/4)
        if abs(center) < .8 or int(aligned.sum()) < max(4,math.ceil(strips*.6)):
            continue
        values = np.zeros(strips,dtype=np.complex128)
        supported = np.zeros(strips,dtype=bool)
        values[np.asarray(indices)[aligned]] = coeff[aligned]
        supported[np.asarray(indices)[aligned]] = True
        columns.append(_interpolate_coefficients(values,supported,edges,w))
        frequencies.append(frequency)
        report["orders"].append(order)
    if not report["orders"] or report["orders"][0] != 1:
        report["orders"] = []
        return result,report
    columns = np.asarray(columns)
    frequencies = np.asarray(frequencies)
    # Narrow bands have a nonzero DC component relative to clean surroundings.
    # Anchor the waveform to its median over a cycle and avoid correcting
    # excursions of the opposite polarity. A sinusoid remains zero-mean.
    polarity = candidate["profile_polarity"] if report["orders"][:3] == [1,2,3] else None
    offset = np.zeros(w,dtype=np.float64)
    if polarity is not None:
        cycle = np.exp(2j*np.pi*np.arange(256)[:,None]/256 * np.asarray(report["orders"]))
        for left in range(0,w,512):
            right = min(w,left+512)
            offset[left:right] = np.median((cycle @ columns[:,left:right]).real,axis=0)
    report["profile_polarity"] = polarity
    # Chunk the working arrays; do not allocate a full H x W x harmonics tensor.
    chunk = max(1,min(128,262144//w))
    for start in range(0,h,chunk):
        end = min(h,start+chunk)
        phase = np.exp(2j*np.pi*np.arange(start,end)[:,None]*frequencies)
        correction = (phase @ columns).real - offset
        if polarity == "bright":
            correction = np.maximum(correction,0)
        elif polarity == "dark":
            correction = np.minimum(correction,0)
        shift = np.rint(strength*np.clip(correction,-int(max_shift),int(max_shift))).astype(np.int16)
        block = image[start:end]
        rgb = block if image.ndim == 2 else block[:,:,:3]
        low = rgb if image.ndim == 2 else rgb.min(axis=2)
        high = rgb if image.ndim == 2 else rgb.max(axis=2)
        # Limit the shared offset so no channel clips independently.
        shift = np.clip(shift,high.astype(np.int16)-255,low.astype(np.int16))
        if protected_mask is not None:
            shift[protected_mask[start:end]] = 0
        if image.ndim == 3 and image.shape[2] == 4:
            shift[block[:,:,3]==0] = 0
        adjusted = rgb.astype(np.int16)-(shift if image.ndim==2 else shift[:,:,None])
        if image.ndim == 2:
            result[start:end] = adjusted.astype(np.uint8)
        else:
            result[start:end,:,:3] = adjusted.astype(np.uint8)
        report["changed_pixels"] += int(np.count_nonzero(shift))
        report["max_applied_shift"] = max(report["max_applied_shift"],int(np.abs(shift).max()))
    return result,report


def preview_horizontal_bands(image, *, period, strength_percent=75,
                             protected_mask=None):
    """Generate a reviewed correction and measure its residual pattern."""
    if type(strength_percent) is not int or not 0 <= strength_percent <= 100:
        raise ValueError("Expected intensity from 0 to 100 percent")
    from .restoration_band_residual import measure_band_residual
    result, correction = correct_horizontal_bands(
        image, period=period, strength=strength_percent/100,
        protected_mask=protected_mask)
    residual = measure_band_residual(
        image, result, period=correction["period"], protected_mask=protected_mask)
    return result, correction, residual
