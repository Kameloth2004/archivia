"""Read-only multiscale and spatially matched photometric evidence."""
from __future__ import annotations

from collections import Counter
import math
from .restoration_band_photometric import diagnose_photometric_bands, _samples

GRIDS = ((1,1),(2,2),(2,4),(4,4))
TONE_EDGES = (8,48,85,128,170,210,248)


def _matched_evidence(records, orders):
    """Compare tones within the same cycle and spatial half; never pool raw
    amplitudes from unrelated regions. Validate a shared tonal slope on
    disjoint spatial blocks and disjoint cycle groups.
    """
    import numpy as np

    groups = {}
    for tile,cycle,side,band,level,coeff in records:
        groups.setdefault((tile,cycle,side),[]).append((band,level,coeff))
    pairs = []
    for (tile,cycle,side),values in groups.items():
        values.sort(key=lambda v:v[1])
        # One contrast per group, not all combinatorial pairs.
        low,high = values[0],values[-1]
        if high[1]-low[1]<25:
            continue
        pairs.append((tile,cycle,side,low,high))
    result = dict(status="insufficient_context",matched_groups=len(pairs),
                  spatial_blocks=len({p[0] for p in pairs}),
                  cycles=len({p[1] for p in pairs}),harmonics=[])
    if len(pairs)<12 or result["spatial_blocks"]<4 or result["cycles"]<6:
        result["reasons"]=["need_12_matched_groups_4_blocks_6_cycles"]
        return result
    tiles = np.array([p[0] for p in pairs])
    cycles = np.array([p[1] for p in pairs])
    delta = np.array([(p[4][1]-p[3][1])/255 for p in pairs])
    low = np.stack([np.atleast_1d(p[3][2]) for p in pairs])
    high = np.stack([np.atleast_1d(p[4][2]) for p in pairs])
    target = high-low
    # Separate spatial rows/columns via tile parity; separate cycles too.
    # Train on one spatial partition, evaluate the other. Cycle validation
    # is an additional independent split, not a claim of statistical independence.
    splits = {"spatial":tiles%2,"cycles":cycles%2}
    def rms(x):
        return float(np.sqrt(np.mean(np.abs(x)**2)))
    for k,order in enumerate(orders):
        y = target[:,k]
        errors = {}
        slopes = {}
        for name,split in splits.items():
            pred = np.empty_like(y)
            valid = True
            fitted = []
            for parity in (0,1):
                train = split==parity
                if train.sum()<6 or (~train).sum()<6:
                    valid = False
                    break
                slope = np.sum(delta[train]*y[train])/np.sum(delta[train]**2)
                pred[~train] = slope*delta[~train]
                fitted.append(slope)
            if valid:
                errors[name]=rms(y-pred)
                slopes[name]=[dict(real=float(v.real),imag=float(v.imag)) for v in fitted]
        null = rms(y)
        # Phase agreement is meaningful only when both amplitudes exceed floor.
        strong = (np.abs(low[:,k])>=.75)&(np.abs(high[:,k])>=.75)
        phase = np.abs(np.angle(high[strong,k]*np.conj(low[strong,k])))
        coherence = float(np.mean(phase<=np.pi/4)) if phase.size else None
        contrast = float(np.median(np.abs(low[:,k])-np.abs(high[:,k])))
        supported = bool(len(errors)==2 and null>=.75 and
                         all(e<=.85*null and null-e>=.15 for e in errors.values())
                         and phase.size>=12 and coherence>=.75)
        result["harmonics"].append(dict(order=order,null_rms=null,validation_rms=errors,
            slopes=slopes,median_shadow_minus_bright_amplitude=contrast,
            phase_agreement=coherence,phase_pairs=int(phase.size),
            status="review_required" if supported else "weak_or_inconsistent"))
    result["status"]="review_required" if any(h["status"]=="review_required" for h in result["harmonics"]) else "no_consistent_evidence"
    return result


def diagnose_photometric_multiscale(image, *, period, excluded_mask=None, orders=(1,2,3)):
    """Four unchanged baseline grids plus finer matched tonal comparisons.

    Harmonic coefficients are in encoded luminance units. No correction,
    automatic model promotion, physical interpretation or extrapolation.
    """
    import numpy as np

    baseline = diagnose_photometric_bands(image,period=period,excluded_mask=excluded_mask,
                                          columns=1,max_rows=1)
    if (not isinstance(orders,(list,tuple)) or not orders or len(orders)>5
            or any(type(k) is not int or not 1<=k<period/2 for k in orders)
            or len(set(orders))!=len(orders) or orders[0]!=1):
        raise ValueError("Expected unique orders beginning at 1, below Nyquist")
    scales = [baseline]
    for rows,cols in GRIDS[1:]:
        scales.append(diagnose_photometric_bands(image,period=period,
                     excluded_mask=excluded_mask,columns=cols,max_rows=rows))
    summaries = []
    for (rows,cols),scale in zip(GRIDS,scales):
        summaries.append(dict(requested_grid=[rows,cols],actual_grid=[scale["rows"],scale["columns"]],
            status=scale["status"],model_counts=scale["model_counts"],
            cell_status_counts=dict(Counter(c["status"] for c in scale["cells"])),
            rejection_counts=dict(Counter(r for c in scale["cells"] for r in c.get("reasons",[]))),
            cells=scale["cells"]))
    h,w=image.shape[:2]
    nr=min(4,h//math.ceil(8*period))
    nc=min(4,w//48)
    records=[]
    sampling=Counter()
    if nr and nc:
        ye=np.linspace(0,h,nr+1,dtype=int)
        xe=np.linspace(0,w,nc+1,dtype=int)
        for i in range(nr):
            for j in range(nc):
                y0,y1,x0,x1=map(int,(ye[i],ye[i+1],xe[j],xe[j+1]))
                sl=(slice(y0,y1),slice(x0,x1))
                block=image[sl]
                if image.ndim==2:
                    luma=block.astype(float)
                    valid=(block>2)&(block<253)
                else:
                    rgb=block[:,:,:3]
                    luma=rgb@np.array([.2126,.7152,.0722])
                    valid=((rgb>2)&(rgb<253)).all(axis=2)
                    if image.shape[2]==4:
                        valid &= block[:,:,3]>0
                if excluded_mask is not None:
                    valid &= ~excluded_mask[sl]
                stats={}
                for sample in _samples(luma,valid,y0,float(period),diagnostics=stats,
                                       orders=tuple(orders),tone_edges=TONE_EDGES):
                    records.append((i*nc+j,*sample))
                sampling.update(stats)
    matched=_matched_evidence(records,orders)
    matched.update(grid=[nr,nc],tone_edges=list(TONE_EDGES),sampling=dict(sampling),
                   samples=len(records))
    return dict(period=float(period),scales=summaries,matched=matched,
                status="review_required" if any(s["status"]=="review_required" for s in scales)
                or matched["status"]=="review_required" else "no_consistent_evidence")
