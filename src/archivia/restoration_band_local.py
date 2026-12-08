"""Read-only local evidence of a reviewed periodic family in Y, R-G and B-G."""
from __future__ import annotations

import math

from .restoration_band_diagnostics import diagnose_horizontal_bands
from .native_bridge import restoration_profiles


def _profiles(block, excluded):
    """Robust vertical differences; each channel uses the same valid pairs."""
    import numpy as np

    h,w = block.shape[:2]
    valid = np.ones((h,w),dtype=bool)
    if excluded is not None:
        valid &= ~excluded
    if block.ndim == 3 and block.shape[2] == 4:
        valid &= block[:,:,3] > 0
    pairs = valid[1:] & valid[:-1]
    rows = pairs.sum(axis=1) >= max(4,math.ceil(w*.5))
    if rows.mean() < .95:
        return None
    if block.ndim == 2:
        channels = (("luma",block.astype(np.float32)),)
    else:
        r,g,b = (block[:,:,i].astype(np.float32) for i in range(3))
        channels = (("luma",.2126*r+.7152*g+.0722*b),
                    ("red_green",r-g),("blue_green",b-g))
    result = {}
    for name,values in channels:
        delta = np.diff(values,axis=0)
        delta[~pairs] = np.nan
        samples = delta[rows]
        center = np.nanmedian(samples,axis=1)
        profile = np.empty(h-1,dtype=np.float64)
        profile[rows] = np.nanmean(np.clip(samples,center[:,None]-2.,
                                          center[:,None]+2.),axis=1)
        if not rows.all():
            profile[~rows] = np.interp(np.flatnonzero(~rows),
                np.flatnonzero(rows),profile[rows])
        result[name] = profile
    return result


def _local_channel(first, second, *, start, period, orders):
    """Measure the same frequencies in independent halves of one cell."""
    import numpy as np

    n = len(first)
    t = np.arange(n,dtype=np.float64)
    window = np.hanning(n)
    profiles = np.stack((first,second))
    # Remove the weighted DC term (constant vertical gradient).
    profiles -= (profiles @ window / window.sum())[:,None]
    weighted = profiles * window
    components = []
    for order in orders:
        f = order/period
        # Correct the derivative response and retain a common row-zero phase.
        def coefficient(freq):
            raw = 2*(weighted @ np.exp(-2j*np.pi*freq*t))/window.sum()
            return raw/np.expm1(2j*np.pi*freq)
        local = coefficient(f)
        absolute = local*np.exp(-2j*np.pi*f*start)
        amp = np.abs(local)
        side = [f+k/n for k in (-3,-2,2,3)]
        side = [s for s in side if 0 < s < .5
                and all(abs(s-o/period) >= 1.5/n for o in orders)]
        if len(side) >= 2:
            noise = np.median(np.stack([np.abs(coefficient(s))**2 for s in side]),axis=0)
            ratio = float(np.min(amp**2/np.maximum(noise,1e-6)))
        else:
            ratio = None
        phase_difference = float(abs(np.angle(local[0]*np.conj(local[1]))))
        common = absolute.mean()
        supported = bool(amp.min() >= .75 and ratio is not None
                         and ratio >= 4. and phase_difference <= np.pi/4)
        components.append(dict(order=order,amplitude=float(abs(common)),
            half_amplitudes=[float(v) for v in amp],
            phase_rad=float(np.angle(common)),phase_difference_rad=phase_difference,
            spectral_ratio=ratio,supported=supported,
            coefficient_real=float(common.real),coefficient_imag=float(common.imag)))
    return dict(rms=float(np.sqrt(sum(c["amplitude"]**2 for c in components)/2)),
                supported_rms=float(np.sqrt(sum(c["amplitude"]**2 for c in components
                                                if c["supported"])/2)),
                components=components)


def diagnose_local_band_residual(image, *, period, excluded_mask=None,
                                 columns=8, max_rows=8, backend="auto"):
    """Return a scalar-only, JSON-compatible grid; never modify image or mask.

    Revalidate the selected global luminance period. Measure its observed
    harmonics locally in luminance and two signed RGB differences. Each
    cell contains at least six cycles and two horizontal half-samples.
    Evidence requires agreement between halves and contrast against nearby
    frequencies. A measured coefficient alone does not authorize repair.
    The thresholds are conservative heuristics, not damage probabilities.
    """
    import numpy as np

    if (isinstance(period,(bool,np.bool_))
            or not isinstance(period,(int,float,np.integer,np.floating))
            or not math.isfinite(period) or not 3 <= period <= 128):
        raise ValueError("Invalid period")
    if type(columns) is not int or not 4 <= columns <= 16:
        raise ValueError("Expected 4 to 16 columns")
    if type(max_rows) is not int or not 1 <= max_rows <= 8:
        raise ValueError("Expected 1 to 8 rows")
    diagnosis = diagnose_horizontal_bands(image,strips=columns,
                                          excluded_mask=excluded_mask)
    h,w = image.shape[:2]
    report = dict(status="insufficient_context",period=float(period),
                  rows=0,columns=columns,orders=[],cells=[],supported_cells=0)
    matches = [c for c in diagnosis["candidates"]
               if abs(c["period"]-period) <= max(.15,.01*period)]
    if len(matches) != 1:
        report["status"] = ("insufficient_context" if diagnosis["status"]=="insufficient_context"
                            else "unsupported_or_ambiguous_period")
        return report
    candidate = matches[0]
    period = candidate["period"]
    orders = [1]+sorted({v["order"] for v in candidate["harmonics"]
                         if v["order"]/period < .5})
    rows = min(max_rows,h//max(32,math.ceil(6*period)+1))
    report.update(period=period,orders=orders)
    if rows < 1 or w < 16*columns:
        return report
    ye = np.linspace(0,h,rows+1,dtype=int)
    xe = np.linspace(0,w,columns+1,dtype=int)
    report["rows"] = rows
    for i in range(rows):
        y0,y1 = int(ye[i]),int(ye[i+1])
        for j in range(columns):
            x0,x1 = int(xe[j]),int(xe[j+1])
            mid = (x0+x1)//2
            cell = dict(row=i,column=j,bounds=[y0,y1,x0,x1],
                        global_support=j in candidate["strip_indices"],
                        status="insufficient_context",channels={})
            report["cells"].append(cell)
            halves = []
            for left,right in ((x0,mid),(mid,x1)):
                sl = (slice(y0,y1),slice(left,right))
                halves.append(restoration_profiles(image[sl],
                    None if excluded_mask is None else excluded_mask[sl],backend=backend))
            if any(p is None for p in halves):
                continue
            cell["channels"] = {name:_local_channel(halves[0][name],halves[1][name],
                start=y0,period=period,orders=orders) for name in halves[0]}
            evidence = any(c["supported_rms"] > 0 for c in cell["channels"].values())
            # Outside globally supported strips, keep measurements for review,
            # but do not label the cell as eligible for automatic refinement.
            cell["status"] = ("unsupported_region" if not cell["global_support"]
                              else "evidence" if evidence else "weak")
            if cell["status"] == "evidence":
                report["supported_cells"] += 1
    report["status"] = "review_required" if report["supported_cells"] else "no_local_evidence"
    return report
