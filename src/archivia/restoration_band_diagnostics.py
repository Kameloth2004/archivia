"""Read-only evidence of coherent horizontal periodic patterns; no repair."""
from __future__ import annotations

import math

MAX_PIXELS = 8_000_000


def _regional_profiles(image, excluded, strips, *, bounded_mean=False):
    import numpy as np

    h, w = image.shape[:2]
    profiles, indices = [], []
    edges = np.linspace(0, w, strips + 1, dtype=int)
    for index, (left, right) in enumerate(zip(edges[:-1], edges[1:])):
        block = image[:, left:right]
        if image.ndim == 2:
            luminance = block.astype(np.float32)
        else:
            luminance = (0.2126 * block[:,:,0].astype(np.float32)
                         + 0.7152 * block[:,:,1] + 0.0722 * block[:,:,2]).astype(np.float32)
        valid = np.ones((h, right-left), dtype=bool)
        if image.ndim == 3 and image.shape[2] == 4:
            valid &= block[:,:,3] > 0
        if excluded is not None:
            valid &= ~excluded[:,left:right]
        pair = valid[1:] & valid[:-1]
        rows = pair.sum(axis=1) >= max(4, math.ceil((right-left)*0.5))
        if rows.mean() < 0.95:
            continue
        delta = np.diff(luminance, axis=0)
        delta[~pair] = np.nan
        profile = np.empty(h-1, dtype=np.float64)
        samples = delta[rows]
        center = np.nanmedian(samples, axis=1)
        if bounded_mean:
            # Preserve fractional row differences lost to quantization by
            # averaging within two luminance levels of the robust center.
            # NaNs remain excluded; large local outliers have bounded impact.
            profile[rows] = np.nanmean(np.clip(samples, center[:, None]-2.,
                                             center[:, None]+2.), axis=1)
        else:
            profile[rows] = center
        if not rows.all():
            profile[~rows] = np.interp(np.flatnonzero(~rows), np.flatnonzero(rows), profile[rows])
        profile -= profile.mean()
        profiles.append(profile)
        indices.append(index)
    return np.asarray(profiles), indices


def _estimate_band_width(candidate, weighted, window, indices):
    """Half-height width of a dominant excursion in the observed Fourier family.

    This describes a band-limited waveform, not the physical size of damage.
    No estimate for a sinusoid or a waveform with ambiguous polarity/peaks.
    """
    import numpy as np

    candidate.update(profile_width_px=None, profile_polarity=None,
                     profile_resolution_px=None, profile_center_px=None)
    orders = [1] + sorted({h["order"] for h in candidate["harmonics"]})
    if len(orders) < 3 or orders[:3] != [1,2,3]:
        return
    selected = [indices.index(i) for i in candidate["strip_indices"]]
    period = candidate["period"]
    n = weighted.shape[1]
    positions = np.arange(n)
    phase = np.arange(1024)/1024
    waveform = np.zeros_like(phase)
    for order in orders:
        frequency = order/period
        if frequency >= .5:
            return
        # Undo the response of the forward row difference, retaining phase.
        coeff = (weighted[selected] @ np.exp(-2j*np.pi*frequency*positions))
        coeff = 2*coeff/window.sum()/np.expm1(2j*np.pi*frequency)
        robust = np.median(coeff.real)+1j*np.median(coeff.imag)
        waveform += np.real(robust*np.exp(2j*np.pi*order*phase))
    waveform -= np.median(waveform)
    positive, negative = float(waveform.max()), float(-waveform.min())
    if max(positive,negative) < 1 or max(positive,negative) < 1.5*min(positive,negative):
        return
    bright = positive > negative
    excursion = waveform if bright else -waveform
    above = excursion >= excursion.max()*.5
    # A unique circular interval is required; separated peaks are ambiguous.
    starts = np.flatnonzero(above & ~np.roll(above,1))
    if len(starts) != 1:
        return
    width = float(above.mean()*period)
    # Midpoint of the unique circular half-height interval. The forward
    # difference response was undone above, so phase zero is source row 0.
    center = float(((starts[0] + (int(above.sum())-1)/2) % len(phase))
                   / len(phase)*period)
    if width > period*.35:
        return
    candidate.update(profile_width_px=width,
                     profile_polarity="bright" if bright else "dark",
                     profile_resolution_px=float(period/(2*max(orders))),
                     profile_center_px=center)


def diagnose_horizontal_bands(image, *, min_period=3.0, max_period=128.0,
                              strips=8, excluded_mask=None):
    """Estimate periodicity shared across horizontal regions, without changing pixels.

    Ratios, amplitudes and phase agreement are evidence, not calibrated
    probabilities. Genuine repeating horizontal detail can pass the same tests.
    A candidate must be visually reviewed before any correction.
    """
    import numpy as np

    if (not isinstance(image, np.ndarray) or image.dtype != np.uint8
            or image.ndim not in (2,3) or (image.ndim == 3 and image.shape[2] not in (3,4))):
        raise ValueError("Expected uint8 grayscale, RGB or RGBA image")
    h,w = image.shape[:2]
    if not 0 < h*w <= MAX_PIXELS:
        raise ValueError("Invalid image size")
    if type(strips) is not int or not 4 <= strips <= 16:
        raise ValueError("Expected 4 to 16 strips")
    if (not math.isfinite(min_period) or not math.isfinite(max_period)
            or not 2 < min_period <= max_period <= 256):
        raise ValueError("Invalid period range")
    if excluded_mask is not None and (not isinstance(excluded_mask,np.ndarray)
            or excluded_mask.dtype != np.bool_ or excluded_mask.shape != (h,w)):
        raise ValueError("Expected boolean exclusion mask")
    report = dict(status="insufficient_context", strips=strips, usable_strips=0,
                  candidates=[], rejected_peaks=0)
    if h < 32 or w < 8*strips or h-1 < 4*min_period:
        return report
    profiles, indices = _regional_profiles(image,excluded_mask,strips)
    usable = len(indices)
    report["usable_strips"] = usable
    if usable < max(4,math.ceil(strips*.6)):
        return report
    n = h-1
    window = np.hanning(n)
    weighted = profiles * window
    spectrum = np.fft.rfft(weighted,axis=1)
    power = np.abs(spectrum)**2
    aggregate = np.median(power,axis=0)
    # Convert derivative power back to equivalent luminance amplitude.
    bins = np.arange(len(aggregate))
    denom = np.maximum(2*np.sin(np.pi*bins/n),1e-12)
    amplitudes = 2*np.sqrt(aggregate)/window.sum()/denom
    peaks = []
    for k in range(4,len(aggregate)-1):
        if not min_period-.25 <= n/k <= min(max_period+.5,n/4):
            continue
        if aggregate[k] <= aggregate[k-1] or aggregate[k] < aggregate[k+1]:
            continue
        neighbors = np.r_[max(1,k-8):max(1,k-2), k+3:min(len(aggregate),k+9)]
        if len(neighbors) < 4:
            continue
        background = np.median(power[:,neighbors],axis=1)
        ratios = power[:,k]/np.maximum(background,1e-9)
        ratio = float(np.median(ratios))
        if ratio >= 8 and amplitudes[k] >= 1:
            peaks.append((float(amplitudes[k]),k,ratios,ratio))
    accepted = []
    for _,k,ratios,ratio in sorted(peaks,key=lambda p:p[0],reverse=True)[:32]:
        a,b,c = np.log(np.maximum(aggregate[k-1:k+2],1e-12))
        curvature = a-2*b+c
        offset = float(np.clip(.5*(a-c)/curvature,-.5,.5)) if curvature < 0 else 0.
        frequency = (k+offset)/n
        period = 1/frequency
        if not min_period <= period <= min(max_period,n/4):
            continue
        # Evaluate all strips at the same refined frequency and phase origin.
        coeff = (weighted @ np.exp(-2j*np.pi*frequency*np.arange(n)))
        amp = 2*np.abs(coeff)/window.sum()/(2*np.sin(np.pi*frequency))
        good = (ratios >= 6) & (amp >= 1.)
        phases = coeff[good]/np.maximum(np.abs(coeff[good]),1e-12)
        center = phases.mean() if len(phases) else 0j
        coherence = float(abs(center))
        aligned = good & (np.abs(np.angle(coeff*np.exp(-1j*np.angle(center)))) <= np.pi/4)
        support = int(aligned.sum())
        if support < max(4,math.ceil(strips*.6)) or coherence < .8:
            report["rejected_peaks"] += 1
            continue
        accepted.append(dict(period=float(period), amplitude=float(np.median(amp[aligned])),
            spectral_ratio=ratio, phase_coherence=coherence, support_fraction=support/strips,
            strip_indices=[indices[i] for i in np.flatnonzero(aligned)], harmonics=[]))
    # Group only observed integer multiples; never invent an absent fundamental.
    families = []
    for candidate in sorted(accepted,key=lambda c:c["period"],reverse=True):
        f = 1/candidate["period"]
        parent = None
        for family in families:
            base = 1/family["period"]
            order = round(f/base)
            if (2 <= order <= 8 and abs(f-order*base) <= max(.65/n,.005*f)
                    and family["amplitude"] >= .25*candidate["amplitude"]):
                parent = family
                break
        if parent is None:
            families.append(candidate)
        else:
            parent["harmonics"].append(dict(order=order,period=candidate["period"],
                                             amplitude=candidate["amplitude"]))
    families.sort(key=lambda c:c["amplitude"]*c["support_fraction"],reverse=True)
    report["candidates"] = families[:5]
    for candidate in report["candidates"]:
        _estimate_band_width(candidate,weighted,window,indices)
    report["status"] = ("candidate" if len(families)==1 else "review" if families or report["rejected_peaks"] else "none")
    return report
