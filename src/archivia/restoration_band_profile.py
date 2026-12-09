"""Independent read-only phase-folded diagnostic for a reviewed period."""
from __future__ import annotations

import math
from .native_bridge import restoration_profiles
from .restoration_band_diagnostics import MAX_PIXELS


def _fold(profile, start, period, bins):
    """Resample complete cycles at common absolute phase, then robustly combine.

    Input is a forward difference at integer source rows. The returned
    waveform remains in difference units until derivative inversion.
    """
    import numpy as np

    first = math.ceil(start/period)
    stop = math.floor((start+len(profile)-1)/period)
    phase = np.arange(bins)/bins
    cycles = np.array([np.interp((k+phase)*period-start,
                       np.arange(len(profile)),profile)
                       for k in range(first,stop)])
    if len(cycles) < 4:
        return None
    cycles -= cycles.mean(axis=1,keepdims=True)
    return cycles


def _integrate(cycles, period):
    """Invert the discrete forward difference below the source Nyquist."""
    import numpy as np

    bins = cycles.shape[1]
    spectrum = np.fft.rfft(cycles,axis=1)
    orders = np.arange(spectrum.shape[1])
    valid = (orders>0)&(orders/period<.5)&(orders<bins/2)
    integrated = np.zeros_like(spectrum)
    integrated[:,valid] = spectrum[:,valid]/np.expm1(2j*np.pi*orders[valid]/period)
    return np.fft.irfft(integrated,n=bins,axis=1)


def _rms(values):
    import numpy as np
    return float(np.sqrt(np.mean(values**2)))


def _measure(first, second, start, period, bins, modeled_orders):
    import numpy as np

    a,b = (_fold(p,start,period,bins) for p in (first,second))
    if a is None or b is None:
        return None
    a,b = _integrate(a,period),_integrate(b,period)
    left,right = np.median(a,axis=0),np.median(b,axis=0)
    full = (left+right)/2
    full -= full.mean()
    spectrum = np.fft.rfft(full)
    modeled = np.zeros_like(spectrum)
    for k in modeled_orders:
        if k < len(spectrum):
            modeled[k] = spectrum[k]
    harmonic = np.fft.irfft(modeled,n=bins)
    remainder = full-harmonic
    rms = _rms(full)
    disagreement = _rms(left-right)
    # Independent cycles, not just agreement between horizontal halves.
    scatter = float(np.median([_rms(c-center)
                    for cycles,center in ((a,left),(b,right)) for c in cycles]))
    supported = bool(rms>=.75 and disagreement<=rms*.75 and scatter<=rms)
    # The omitted waveform needs its own evidence: a strong fundamental
    # must not authorize correction of unrelated high-frequency noise.
    def omitted(values):
        spectrum = np.fft.rfft(values,axis=-1)
        spectrum[...,modeled_orders] = 0
        return np.fft.irfft(spectrum,n=bins,axis=-1)
    rem_left,rem_right = omitted(left),omitted(right)
    rem_rms = _rms(remainder)
    rem_disagreement = _rms(rem_left-rem_right)
    rem_scatter = float(np.median([_rms(c-center)
        for cycles,center in ((omitted(a),rem_left),(omitted(b),rem_right))
        for c in cycles]))
    remaining_supported = bool(rem_rms>=.75 and rem_disagreement<=rem_rms*.75
                               and rem_scatter<=rem_rms)
    return dict(remaining_supported=remaining_supported,
                remaining_half_disagreement_rms=rem_disagreement,
                remaining_cycle_scatter_rms=rem_scatter,
                profile=full.tolist(),modeled_profile=harmonic.tolist(),
                remaining_profile=remainder.tolist(),full_rms=rms,
                modeled_rms=_rms(harmonic),remaining_rms=_rms(remainder),
                half_disagreement_rms=disagreement,cycle_scatter_rms=scatter,
                cycles=int(len(a)),supported=supported)


def _measure_vectorized(first, second, start, period, bins, modeled_orders):
    import numpy as np

    a,b = (_fold(p,start,period,bins) for p in (first,second))
    if a is None or b is None:
        return None
    a,b = _integrate(a,period),_integrate(b,period)
    left,right = np.median(a,axis=0),np.median(b,axis=0)
    full = (left+right)/2
    full -= full.mean()
    spectrum = np.fft.rfft(full)
    modeled = np.zeros_like(spectrum)
    for k in modeled_orders:
        if k < len(spectrum):
            modeled[k] = spectrum[k]
    harmonic = np.fft.irfft(modeled,n=bins)
    remainder = full-harmonic
    rms = _rms(full)
    disagreement = _rms(left-right)
    # Same row-wise reduction; avoid one Python call per cycle.
    def cycle_scatter(a, left, b, right):
        values = np.concatenate((a-left,b-right),axis=0)
        return float(np.median(np.sqrt(np.mean(values**2,axis=1))))
    scatter = cycle_scatter(a,left,b,right)
    supported = bool(rms>=.75 and disagreement<=rms*.75 and scatter<=rms)
    # The omitted waveform needs its own evidence: a strong fundamental
    # must not authorize correction of unrelated high-frequency noise.
    def omitted(values):
        spectrum = np.fft.rfft(values,axis=-1)
        spectrum[...,modeled_orders] = 0
        return np.fft.irfft(spectrum,n=bins,axis=-1)
    rem_left,rem_right = omitted(np.stack((left,right)))
    rem_rms = _rms(remainder)
    rem_disagreement = _rms(rem_left-rem_right)
    rem_a,rem_b = np.split(omitted(np.concatenate((a,b),axis=0)),[len(a)],axis=0)
    rem_scatter = cycle_scatter(rem_a,rem_left,rem_b,rem_right)
    remaining_supported = bool(rem_rms>=.75 and rem_disagreement<=rem_rms*.75
                               and rem_scatter<=rem_rms)
    return dict(remaining_supported=remaining_supported,
                remaining_half_disagreement_rms=rem_disagreement,
                remaining_cycle_scatter_rms=rem_scatter,
                profile=full.tolist(),modeled_profile=harmonic.tolist(),
                remaining_profile=remainder.tolist(),full_rms=rms,
                modeled_rms=_rms(harmonic),remaining_rms=_rms(remainder),
                half_disagreement_rms=disagreement,cycle_scatter_rms=scatter,
                cycles=int(len(a)),supported=supported)


def diagnose_periodic_profile(image, *, period, modeled_orders=(1,),
                              excluded_mask=None, columns=8, max_rows=8, backend="auto"):
    """Measure a user-reviewed period without requiring fresh global detection.

    Phase zero is source row zero. Fractional periods use linear resampling,
    which can attenuate sharp features. Reports are evidence, not proof of
    damage. No correction is authorized by this diagnostic.
    """
    import numpy as np

    if (not isinstance(image,np.ndarray) or image.dtype!=np.uint8
            or image.ndim not in (2,3)
            or (image.ndim==3 and image.shape[2] not in (3,4))):
        raise ValueError("Expected uint8 grayscale, RGB or RGBA")
    h,w = image.shape[:2]
    if not 0<h*w<=MAX_PIXELS:
        raise ValueError("Invalid image size")
    if (isinstance(period,(bool,np.bool_)) or not isinstance(period,(int,float,np.integer,np.floating))
            or not math.isfinite(period) or not 3<=period<=128):
        raise ValueError("Invalid period")
    if type(columns) is not int or not 4<=columns<=16 or type(max_rows) is not int or not 1<=max_rows<=8:
        raise ValueError("Invalid grid")
    if (not isinstance(modeled_orders,(tuple,list)) or any(type(k) is not int or not 1<=k<period/2 for k in modeled_orders)):
        raise ValueError("Invalid modeled orders")
    if excluded_mask is not None and (not isinstance(excluded_mask,np.ndarray)
            or excluded_mask.dtype!=np.bool_ or excluded_mask.shape!=(h,w)):
        raise ValueError("Expected boolean exclusion mask")
    orders = sorted(set(modeled_orders))
    bins = max(16,2*math.ceil(period))
    rows = min(max_rows,h//(math.ceil(6*period)+2))
    report = dict(status="insufficient_context",period=float(period),phase_bins=bins,
                  modeled_orders=orders,rows=rows,columns=columns,cells=[],supported_cells=0)
    if rows<1 or w<16*columns:
        return report
    ye,xe = np.linspace(0,h,rows+1,dtype=int),np.linspace(0,w,columns+1,dtype=int)
    for i in range(rows):
        for j in range(columns):
            y0,y1,x0,x1 = map(int,(ye[i],ye[i+1],xe[j],xe[j+1]))
            cell = dict(row=i,column=j,bounds=[y0,y1,x0,x1],channels={},
                        status="insufficient_context")
            report["cells"].append(cell)
            mid = (x0+x1)//2
            halves = []
            for left,right in ((x0,mid),(mid,x1)):
                sl = (slice(y0,y1),slice(left,right))
                halves.append(restoration_profiles(image[sl],None if excluded_mask is None else excluded_mask[sl],backend=backend))
            if any(p is None for p in halves):
                continue
            for name in halves[0]:
                metric = _measure_vectorized(halves[0][name],halves[1][name],y0,period,bins,orders)
                if metric is not None:
                    cell["channels"][name] = metric
            if not cell["channels"]:
                continue
            supported = any(m["supported"] for m in cell["channels"].values())
            cell["status"] = "evidence" if supported else "weak_or_inconsistent"
            report["supported_cells"] += int(supported)
    if any(c["channels"] for c in report["cells"]):
        report["status"] = "review_required" if report["supported_cells"] else "no_consistent_evidence"
    return report
