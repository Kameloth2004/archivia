"""Read-only first-harmonic photometric evidence in encoded luminance.

Compare additive, proportional and affine hypotheses on held-out cycles.
This is not a physical sensor model or an authorization to modify pixels.
"""
from __future__ import annotations

import math
from .restoration_band_diagnostics import MAX_PIXELS


def _samples(block, valid, start, period, *, diagnostics=None, orders=(1,), tone_edges=(8,85,170,248)):
    """One robust complex coefficient per cycle, horizontal half and tone band."""
    import numpy as np

    h,w = block.shape
    samples = []
    stats = dict(complete_cycles=0, short_cycles=0, ill_conditioned_cycles=0,
                 column_cycles=0, excluded_column_cycles=0, noisy_column_cycles=0,
                 sparse_groups=0, incoherent_groups=0, accepted_groups=0)
    if diagnostics is not None:
        diagnostics.update(stats)
        stats = diagnostics
    first = math.ceil(start/period)
    stop = math.floor((start+h)/period)
    for cycle in range(first,stop):
        lo = max(0,math.ceil(cycle*period)-start)
        hi = min(h,math.ceil((cycle+1)*period)-start)
        stats['complete_cycles'] += 1
        if hi-lo<max(8,2+2*len(orders)+2):
            stats['short_cycles'] += 1
            continue
        t = np.arange(start+lo,start+hi,dtype=float)
        angle = 2*np.pi*t/period
        trend = (t-t.mean())/period
        design = np.column_stack([np.ones(len(t)),trend]+[v for k in orders for v in (np.cos(k*angle),np.sin(k*angle))])
        if np.linalg.cond(design)>20:
            stats['ill_conditioned_cycles'] += 1
            continue
        # No interpolation over excluded, clipped or transparent observations.
        good = valid[lo:hi].all(axis=0)
        stats['column_cycles'] += w
        stats['excluded_column_cycles'] += int((~good).sum())
        if not good.any():
            continue
        indices = np.flatnonzero(good)
        fit = np.linalg.lstsq(design,block[lo:hi,indices],rcond=None)[0]
        level = fit[0]
        coefficient = fit[2::2]-1j*fit[3::2]
        # Fit residual provides a conservative screen against strong texture.
        noise = np.sqrt(np.mean((block[lo:hi,indices]-design@fit)**2,axis=0))
        stats['noisy_column_cycles'] += int((noise>6).sum())
        for side in (0,1):
            horizontal = (indices<w//2) if side==0 else (indices>=w//2)
            for band,(low,high) in enumerate(zip(tone_edges[:-1],tone_edges[1:])):
                select = horizontal&(level>=low)&(level<high)&(noise<=6)
                if select.sum()<4:
                    stats['sparse_groups'] += 1
                    continue
                c = coefficient[:,select]
                center = np.median(c.real,axis=1)+1j*np.median(c.imag,axis=1)
                scatter = np.median(np.abs(c-center[:,None]),axis=1)
                if scatter[0]>max(1.5,abs(center[0])):
                    stats['incoherent_groups'] += 1
                    continue
                stats['accepted_groups'] += 1
                samples.append((cycle,side,band,float(np.median(level[select])),
                                complex(center[0]) if len(orders)==1 else center))
    return samples


def _compare(samples):
    import numpy as np

    if len(samples)<12:
        return dict(status="insufficient_context",model=None,samples=len(samples),
                    reasons=['fewer_than_12_samples'])
    cycles = np.array([s[0] for s in samples])
    sides = np.array([s[1] for s in samples])
    bands = np.array([s[2] for s in samples])
    level = np.array([s[3] for s in samples])
    target = np.array([s[4] for s in samples])
    counts = [int((bands==i).sum()) for i in range(3)]
    report = dict(status="insufficient_context",model=None,samples=len(samples),
                  cycles=int(len(np.unique(cycles))),tone_counts=counts,
                  level_span=float(np.ptp(level)))
    # Both held-out folds need brightness diversity and independent halves.
    folds = [(cycles%2==i) for i in (0,1)]
    reasons = []
    for i,f in enumerate(folds):
        if not f.any():
            reasons.append(f'fold_{i}_empty')
            continue
        if len(np.unique(cycles[f]))<3:
            reasons.append(f'fold_{i}_few_cycles')
        if np.ptp(level[f])<40:
            reasons.append(f'fold_{i}_low_tonal_span')
        if len(np.unique(bands[f]))<2:
            reasons.append(f'fold_{i}_few_tones')
        if any(np.sum(f&(sides==side))<3 for side in (0,1)):
            reasons.append(f'fold_{i}_few_half_samples')
    if reasons:
        report['reasons'] = reasons
        return report
    x = level/255.
    designs = {"additive":np.ones((len(x),1)),
               "multiplicative":x[:,None],
               "hybrid":np.column_stack((np.ones(len(x)),x))}
    predictions = {}
    coefficients = {}
    for name,design in designs.items():
        pred = np.empty_like(target)
        for train in folds:
            coef = np.linalg.lstsq(design[train],target[train],rcond=None)[0]
            pred[~train] = design[~train]@coef
        predictions[name] = pred
        coef = np.linalg.lstsq(design,target,rcond=None)[0]
        coefficients[name] = [{"real":float(c.real),"imag":float(c.imag)} for c in coef]
    def rms(v):
        return float(np.sqrt(np.mean(np.abs(v)**2)))
    errors = {name:rms(target-pred) for name,pred in predictions.items()}
    null = rms(target)
    report.update(null_rms=null,validation_rms=errors,coefficients=coefficients,
                  tone_evidence=[dict(band=i,samples=counts[i],
                       level=float(np.median(level[bands==i])),
                       amplitude=float(abs(np.mean(target[bands==i]))),
                       phase_rad=float(np.angle(np.mean(target[bands==i]))))
                       for i in range(3) if counts[i]])
    # Prefer a simpler model unless held-out evidence gives material improvement.
    # If simple models are indistinguishable, do not declare a winner.
    best = min(("additive","multiplicative"),key=errors.get)
    other = "multiplicative" if best=="additive" else "additive"
    def improves(a,b):
        return a<=.85*b and b-a>=.15
    if improves(errors["hybrid"],errors[best]):
        best = "hybrid"
    elif not improves(errors[best],errors[other]):
        report["status"]="ambiguous_models"
        report["reasons"]=["model_margin_below_threshold"]
        return report
    if null<.75 or not improves(errors[best],null):
        report["status"]="weak_or_inconsistent"
        report["reasons"]=["weak_signal_or_no_null_improvement"]
        return report
    for side in (0,1):
        sel = sides==side
        if not improves(rms((target-predictions[best])[sel]),rms(target[sel])):
            report["status"]="weak_or_inconsistent"
            report["reasons"]=[f"half_{side}_no_null_improvement"]
            return report
    report.update(status="review_required",model=best)
    return report


def diagnose_photometric_bands(image, *, period, excluded_mask=None,
                               columns=4, max_rows=4):
    """Measure regional first-harmonic hypotheses; return JSON-safe evidence.

    Luminance is encoded RGB luma (not linear light). Saturation and any
    excluded pixel invalidate its entire column-cycle. Natural periodic
    structures can mimic damage. No pixel is modified.
    """
    import numpy as np

    if (not isinstance(image,np.ndarray) or image.dtype!=np.uint8 or
            image.ndim not in (2,3) or
            (image.ndim==3 and image.shape[2] not in (3,4))):
        raise ValueError("Expected uint8 grayscale, RGB or RGBA")
    h,w = image.shape[:2]
    if not 0<h*w<=MAX_PIXELS:
        raise ValueError("Invalid image size")
    if (isinstance(period,(bool,np.bool_)) or not isinstance(period,(int,float,np.integer,np.floating))
            or not math.isfinite(period) or not 8<=period<=128):
        raise ValueError("Expected reviewed period 8–128 pixels")
    if type(columns) is not int or not 1<=columns<=16 or type(max_rows) is not int or not 1<=max_rows<=8:
        raise ValueError("Invalid grid")
    if excluded_mask is not None and (not isinstance(excluded_mask,np.ndarray)
            or excluded_mask.dtype!=np.bool_ or excluded_mask.shape!=(h,w)):
        raise ValueError("Expected boolean exclusion mask")
    rows = min(max_rows,h//math.ceil(8*period))
    report = dict(status="insufficient_context",period=float(period),harmonic=1,
                  rows=rows,columns=columns,cells=[],supported_cells=0,
                  model_counts=dict(additive=0,multiplicative=0,hybrid=0))
    if rows<1 or w<24*columns:
        return report
    ye,xe = np.linspace(0,h,rows+1,dtype=int),np.linspace(0,w,columns+1,dtype=int)
    for i in range(rows):
        for j in range(columns):
            y0,y1,x0,x1 = map(int,(ye[i],ye[i+1],xe[j],xe[j+1]))
            sl = (slice(y0,y1),slice(x0,x1))
            block = image[sl]
            if image.ndim==2:
                luma = block.astype(float)
                valid = (block>2)&(block<253)
            else:
                rgb = block[:,:,:3]
                luma = rgb@np.array([.2126,.7152,.0722])
                valid = ((rgb>2)&(rgb<253)).all(axis=2)
                if image.shape[2]==4:
                    valid &= block[:,:,3]>0
            if excluded_mask is not None:
                valid &= ~excluded_mask[sl]
            stats = {}
            cell = _compare(_samples(luma,valid,y0,float(period),diagnostics=stats))
            cell['sampling'] = stats
            cell.update(row=i,column=j,bounds=[y0,y1,x0,x1])
            report["cells"].append(cell)
            if cell["model"] is not None:
                report["supported_cells"] += 1
                report["model_counts"][cell["model"]] += 1
    if report["supported_cells"]:
        report["status"]="review_required"
    elif any(c["status"]!="insufficient_context" for c in report["cells"]):
        report["status"]="no_consistent_evidence"
    return report
