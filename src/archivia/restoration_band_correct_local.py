"""Bounded, CPU-only selective correction of a reviewed periodic residual."""
from __future__ import annotations

from .restoration_band_local import diagnose_local_band_residual, _local_channel
from .native_bridge import (resolve_backend, restoration_profiles,
                            restoration_coefficient_nodes, restoration_wave_field)


def _coefficient_nodes(values, active):
    """Shared corners/edges; zero at every boundary with an inactive cell."""
    import numpy as np

    rows, cols = values.shape
    nodes = np.zeros((2*rows+1,2*cols+1),dtype=np.complex128)
    for y in range(2*rows+1):
        for x in range(2*cols+1):
            y0,y1 = max(0,(y-1)//2),min(rows,y//2+1)
            x0,x1 = max(0,(x-1)//2),min(cols,x//2+1)
            if active[y0:y1,x0:x1].all():
                nodes[y,x] = values[y0:y1,x0:x1].mean()
    return nodes


def _axis_weights(start, stop, cell_start, cell_stop):
    import numpy as np

    position = 2*(np.arange(start,stop)+.5-cell_start)/(cell_stop-cell_start)
    index = np.minimum(position.astype(int),1)
    fraction = position-index
    return index,fraction*fraction*(3-2*fraction)


def _wave(nodes, iy, ix, wy, wx, phase):
    """Evaluate a smooth, piecewise bilinear complex coefficient surface."""
    horizontal = nodes[:,ix]*(1-wx)+nodes[:,ix+1]*wx
    coefficients = horizontal[iy]*(1-wy[:,None])+horizontal[iy+1]*wy[:,None]
    return (coefficients*phase[:,None]).real


def _fixed_measurement(image, diagnosis, active, excluded, *, backend="auto"):
    """Measure only original eligible cell/channel/orders; no redetection."""
    import numpy as np

    totals = {name:[0.,0] for name in active}
    regions = []
    for cell in diagnosis["cells"]:
        i,j = cell["row"],cell["column"]
        names = [name for name,grid in active.items() if grid[i,j].any()]
        if not names:
            continue
        y0,y1,x0,x1 = cell["bounds"]
        mid = (x0+x1)//2
        halves = []
        for left,right in ((x0,mid),(mid,x1)):
            sl = (slice(y0,y1),slice(left,right))
            halves.append(restoration_profiles(image[sl],None if excluded is None else excluded[sl],backend=backend))
        # Protection/alpha and sampling are unchanged by correction.
        if any(p is None for p in halves):
            raise ValueError("Local residual sampling changed")
        region = dict(row=i,column=j,bounds=cell["bounds"],channels={})
        for name in names:
            old_power = new_power = 0.
            count = 0
            metric = _local_channel(halves[0][name],halves[1][name],start=y0,
                period=diagnosis["period"],orders=diagnosis["orders"])
            for k,component in enumerate(metric["components"]):
                if active[name][i,j,k]:
                    totals[name][0] += component["amplitude"]**2/2
                    totals[name][1] += 1
                    old_power += cell["channels"][name]["components"][k]["amplitude"]**2/2
                    new_power += component["amplitude"]**2/2
                    count += 1
            old = float(np.sqrt(old_power/count))
            new = float(np.sqrt(new_power/count))
            reduction = 100*(1-new/old)
            status = ("increased" if new-old >= .5 else
                      "below_threshold" if new <= 1. else "persistent")
            region["channels"][name] = dict(components=count,before_rms=old,
                after_rms=new,reduction_percent=reduction,status=status)
        regions.append(region)
    return ({name:(float(np.sqrt(power/count)) if count else None,count)
            for name,(power,count) in totals.items()},regions)


def preview_local_band_correction(image, *, period, strength_percent=75,
                                  correct_luma=True, correct_chroma=True,
                                  protected_mask=None, selection_mask=None,
                                  columns=8, max_rows=8, max_shift=12,
                                  refine_persistent=False, backend="auto"):
    """Return (preview, report) without applying changes to the source.

    Recompute the local map on the supplied source to prevent using stale
    coefficients. Only supported cell/channel/harmonics above one level
    are eligible; gain ramps to full at 2.5 levels. Shared boundary nodes
    taper to zero beside inactive cells, without writing inside those cells.
    Optional selection limits writes, not diagnostic sampling. A common
    scale limits RGB changes and prevents independent channel clipping.
    The residual metric compares the same eligible cell/channel/orders,
    not a new detection, and is not a visual quality score.
    """
    import numpy as np

    if type(strength_percent) is not int or not 0 <= strength_percent <= 100:
        raise ValueError("Expected intensity from 0 to 100 percent")
    if type(correct_luma) is not bool or type(correct_chroma) is not bool:
        raise ValueError("Expected boolean channel switches")
    if type(max_shift) is not int or not 1 <= max_shift <= 25:
        raise ValueError("Expected maximum shift from 1 to 25 levels")
    if type(refine_persistent) is not bool:
        raise ValueError("Expected boolean refinement switch")
    backend = resolve_backend(backend)
    diagnosis = diagnose_local_band_residual(image,period=period,
        excluded_mask=protected_mask,columns=columns,max_rows=max_rows,backend=backend)
    return _correct_local(image,diagnosis=diagnosis,strength_percent=strength_percent,
        correct_luma=correct_luma,correct_chroma=correct_chroma,
        protected_mask=protected_mask,selection_mask=selection_mask,max_shift=max_shift,
        refine_persistent=refine_persistent,backend=backend)


def _correct_local(image, *, diagnosis, strength_percent, correct_luma,
                   correct_chroma, protected_mask, selection_mask, max_shift,
                   refine_persistent=False, allowed_components=None, backend="auto"):
    import numpy as np

    backend = resolve_backend(backend)
    columns = diagnosis["columns"]
    h,w = image.shape[:2]
    if selection_mask is not None and (not isinstance(selection_mask,np.ndarray)
            or selection_mask.dtype != np.bool_ or selection_mask.shape != (h,w)):
        raise ValueError("Expected boolean selection mask")
    result = image.copy()
    report = dict(status=diagnosis["status"],period=diagnosis["period"],backend=backend,
        rows=diagnosis["rows"],columns=columns,orders=diagnosis["orders"],
        strength_percent=strength_percent,correct_luma=correct_luma,
        correct_chroma=correct_chroma,max_shift=max_shift,
        analyzed_cells=len(diagnosis["cells"]),evidence_cells=diagnosis["supported_cells"],
        eligible_cells=0,changed_pixels=0,max_applied_shift=0,channels={},regions=[])
    if diagnosis["status"] != "review_required":
        return result,report
    rows = diagnosis["rows"]
    orders = diagnosis["orders"]
    names = (["luma"] if correct_luma else []) + (
        ["red_green","blue_green"] if correct_chroma and image.ndim==3 else [])
    active = {name:np.zeros((rows,columns,len(orders)),dtype=bool) for name in names}
    coeff = {name:np.zeros((rows,columns,len(orders)),dtype=np.complex128) for name in names}
    before = {name:[0.,0] for name in names}
    for cell in diagnosis["cells"]:
        if cell["status"] != "evidence":
            continue
        i,j = cell["row"],cell["column"]
        for name in names:
            for k,c in enumerate(cell["channels"][name]["components"]):
                if not c["supported"] or c["amplitude"] <= 1.:
                    continue
                if allowed_components is not None and (i,j,name,k) not in allowed_components:
                    continue
                gain = min(1.,(c["amplitude"]-1.)/1.5)
                active[name][i,j,k] = True
                coeff[name][i,j,k] = gain*complex(c["coefficient_real"],c["coefficient_imag"])
                before[name][0] += c["amplitude"]**2/2
                before[name][1] += 1
    eligible = np.zeros((rows,columns),dtype=bool)
    nodes = {}
    for name in names:
        eligible |= active[name].any(axis=2)
        nodes[name] = [restoration_coefficient_nodes(coeff[name][:,:,k],active[name][:,:,k],backend=backend)
                       for k in range(len(orders))]
    report["eligible_cells"] = int(eligible.sum())
    if not report["eligible_cells"]:
        report["status"] = "no_eligible_components"
        return result,report
    for cell in diagnosis["cells"]:
        i,j = cell["row"],cell["column"]
        if not eligible[i,j] or not strength_percent:
            continue
        y0,y1,x0,x1 = cell["bounds"]
        for top in range(y0,y1,128):
            bottom = min(y1,top+128)
            iy,wy = _axis_weights(top,bottom,y0,y1)
            phases = [np.exp(2j*np.pi*order*np.arange(top,bottom)/diagnosis["period"])
                      for order in orders]
            for left in range(x0,x1,512):
                right = min(x1,left+512)
                ix,wx = _axis_weights(left,right,x0,x1)
                sl = (slice(top,bottom),slice(left,right))
                shape = (bottom-top,right-left)
                allowed = np.ones(shape,dtype=bool)
                if protected_mask is not None:
                    allowed &= ~protected_mask[sl]
                if selection_mask is not None:
                    allowed &= selection_mask[sl]
                if image.ndim == 3 and image.shape[2] == 4:
                    allowed &= image[sl][:,:,3] > 0
                if not allowed.any():
                    continue
                fields = {name:np.zeros(shape,dtype=np.float64)
                          for name in ("luma","red_green","blue_green")}
                for name in names:
                    indices = [k for k in range(len(phases)) if active[name][i,j,k]]
                    if indices:
                        fields[name] = restoration_wave_field(
                            [nodes[name][k][2*i:2*i+3,2*j:2*j+3] for k in indices],
                            iy,ix,wy,wx,[phases[k] for k in indices],backend=backend)
                Y,U,V = (fields[name] for name in ("luma","red_green","blue_green"))
                if image.ndim == 2:
                    shift = Y[:,:,None]
                    source = image[sl][:,:,None]
                    dst = result[sl][:,:,None]
                else:
                    # Inverse of Y=.2126R+.7152G+.0722B, U=R-G, V=B-G.
                    G = Y-.2126*U-.0722*V
                    shift = np.stack((G+U,G,G+V),axis=2)
                    source = image[sl][:,:,:3]
                    dst = result[sl][:,:,:3]
                shift *= strength_percent/100
                src = source.astype(np.float64)
                absolute = np.abs(shift)
                # Scale the vector together, preserving the correction direction.
                headroom = np.where(shift>=0,src,255-src)
                scale = np.minimum(1.,np.min(np.minimum(headroom,max_shift)/
                                     np.maximum(absolute,1e-12),axis=2))
                # Zero components must not constrain other components at limits.
                ratios = np.where(absolute>1e-12,
                    np.minimum(headroom,max_shift)/np.maximum(absolute,1e-12),1.)
                scale = np.minimum(1.,ratios.min(axis=2))
                delta = np.rint(shift*scale[:,:,None]).astype(np.int16)
                delta[~allowed] = 0
                dst[:] = (source.astype(np.int16)-delta).astype(np.uint8)
                report["changed_pixels"] += int(np.count_nonzero(np.any(delta!=0,axis=2)))
                report["max_applied_shift"] = max(report["max_applied_shift"],int(np.abs(delta).max()))
    measured,regions = _fixed_measurement(result,diagnosis,active,protected_mask,backend=backend)
    report["regions"] = regions
    for name,(power,count) in before.items():
        old = float(np.sqrt(power/count)) if count else None
        new,compared = measured[name]
        report["channels"][name] = dict(components=compared,before_rms=old,after_rms=new,
            reduction_percent=None if old is None or old<.5 else 100*(1-new/old))
    report["status"] = "preview_ready"
    if refine_persistent:
        result,report = _refine_persistent(image,result,report,diagnosis,active,
            protected_mask,selection_mask)
    return result,report


def _refine_persistent(source, first, report, diagnosis, active, protected, selection):
    """One conservative extra pass, with fixed original comparison and rollback."""
    import numpy as np

    info = dict(status="no_targets",target_components=0,additional_changed_pixels=0,
                max_additional_shift=0)
    report["refinement"] = info
    if not report["changed_pixels"]:
        return first,report
    # Re-estimate only the original eligible frequencies in persistent cells.
    persistent = {(r["row"],r["column"],name)
                  for r in report["regions"] for name,m in r["channels"].items()
                  if m["status"]=="persistent"}
    allowed = set()
    cells = []
    for cell in diagnosis["cells"]:
        i,j = cell["row"],cell["column"]
        names = [n for n in active if (i,j,n) in persistent]
        if not names:
            continue
        y0,y1,x0,x1 = cell["bounds"]
        mid = (x0+x1)//2
        halves = []
        for left,right in ((x0,mid),(mid,x1)):
            sl = (slice(y0,y1),slice(left,right))
            halves.append(restoration_profiles(first[sl],None if protected is None else protected[sl],backend=report["backend"]))
        if any(p is None for p in halves):
            continue
        channels = {n:_local_channel(halves[0][n],halves[1][n],start=y0,
                    period=diagnosis["period"],orders=diagnosis["orders"])
                    for n in halves[0]}
        for name in names:
            for k,c in enumerate(channels[name]["components"]):
                if active[name][i,j,k] and c["supported"] and c["amplitude"]>1.:
                    allowed.add((i,j,name,k))
        cells.append(dict(cell,channels=channels))
    info["target_components"] = len(allowed)
    if not allowed:
        return first,report
    local = dict(diagnosis,cells=cells,supported_cells=len({(i,j) for i,j,_,_ in allowed}))
    candidate,extra = _correct_local(first,diagnosis=local,strength_percent=50,
        correct_luma=report["correct_luma"],correct_chroma=report["correct_chroma"],
        protected_mask=protected,selection_mask=selection,max_shift=min(4,report["max_shift"]),
        allowed_components=allowed,backend=report["backend"])
    if not extra["changed_pixels"]:
        info["status"] = "no_changes"
        return first,report
    measured,regions = _fixed_measurement(candidate,diagnosis,active,protected,backend=report["backend"])
    previous = {(r["row"],r["column"],n):m["after_rms"]
                for r in report["regions"] for n,m in r["channels"].items()}
    gains = [previous[(r["row"],r["column"],n)]-m["after_rms"]
             for r in regions for n,m in r["channels"].items()]
    # Never accept a measurable regression in any originally compared channel.
    if any(g < -0.05 for g in gains) or not any(g >= .1 for g in gains):
        info["status"] = "rejected_by_measurement"
        return first,report
    # Preserve the original total shift budget, not just the per-pass limit.
    delta = candidate.astype(np.int16)-source.astype(np.int16)
    maximum = int(np.abs(delta).max())
    if maximum > report["max_shift"]:
        info["status"] = "rejected_by_shift_limit"
        return first,report
    report["regions"] = regions
    for name,(new,count) in measured.items():
        metric = report["channels"][name]
        old = metric["before_rms"]
        metric.update(after_rms=new,components=count,
                      reduction_percent=None if old is None or old<.5 else 100*(1-new/old))
    report["changed_pixels"] = int(np.count_nonzero(
        delta if delta.ndim==2 else np.any(delta!=0,axis=2)))
    report["max_applied_shift"] = maximum
    info.update(status="accepted",additional_changed_pixels=extra["changed_pixels"],
                max_additional_shift=extra["max_applied_shift"])
    return candidate,report
