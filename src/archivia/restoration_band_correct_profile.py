"""Bounded CPU-only correction of a reviewed phase-folded profile."""
from __future__ import annotations

from .restoration_band_profile import diagnose_periodic_profile
from .restoration_band_correct_local import _axis_weights
from .native_bridge import resolve_backend, restoration_coefficient_nodes, restoration_wave_field


def preview_periodic_profile_correction(image, *, period, modeled_orders=(1,),
        mode="remaining", strength_percent=75, correct_luma=True,
        correct_chroma=True, protected_mask=None, selection_mask=None,
        columns=8, max_rows=8, max_shift=8, backend="auto", refine_persistent=False):
    """Return a candidate and fixed-grid report, without modifying the source.

    Remaining mode excludes the supplied modeled orders; full mode includes
    the complete supported band-limited waveform. Neither mode proves damage.
    Recompute evidence from the input, and reject a candidate that regresses
    the targeted waveform or substantially increases the other waveform.
    """
    import numpy as np

    if type(refine_persistent) is not bool or (refine_persistent and mode!="full"):
        raise ValueError("Selective refinement requires full profile mode")
    if mode not in ("remaining","full"):
        raise ValueError("Invalid profile correction mode")
    if type(strength_percent) is not int or not 0<=strength_percent<=100:
        raise ValueError("Invalid strength")
    if type(max_shift) is not int or not 1<=max_shift<=25:
        raise ValueError("Invalid shift limit")
    if type(correct_luma) is not bool or type(correct_chroma) is not bool:
        raise ValueError("Invalid channel switches")
    backend = resolve_backend(backend)
    options = dict(period=period,modeled_orders=modeled_orders,
                   excluded_mask=protected_mask,columns=columns,max_rows=max_rows,backend=backend)
    diagnosis = diagnose_periodic_profile(image,**options)
    h,w = image.shape[:2]
    if selection_mask is not None and (not isinstance(selection_mask,np.ndarray)
            or selection_mask.dtype!=np.bool_ or selection_mask.shape!=(h,w)):
        raise ValueError("Expected boolean selection mask")
    result = image.copy()
    report = dict(status="no_eligible_components",period=diagnosis["period"],backend=backend,
        mode=mode,modeled_orders=diagnosis["modeled_orders"],rows=diagnosis["rows"],
        columns=columns,strength_percent=strength_percent,max_shift=max_shift,
        eligible_cells=0,changed_pixels=0,max_applied_shift=0,
        shift_limited_pixels=0,regions=[])
    if diagnosis["rows"]<1 or not diagnosis["cells"]:
        report["status"] = "insufficient_context"
        return result,report
    bins = diagnosis["phase_bins"]
    orders = [k for k in range(1,bins//2) if k/period<.5
              and (mode=="full" or k not in diagnosis["modeled_orders"])]
    names = (["luma"] if correct_luma else []) + (
        ["red_green","blue_green"] if correct_chroma and image.ndim==3 else [])
    shape = (diagnosis["rows"],columns)
    active = {n:np.zeros(shape,dtype=bool) for n in names}
    coeff = {n:np.zeros((*shape,len(orders)),dtype=complex) for n in names}
    target = "remaining" if mode=="remaining" else "full"
    evidence = "remaining_supported" if mode=="remaining" else "supported"
    waveform = "remaining_profile" if mode=="remaining" else "profile"
    for cell in diagnosis["cells"]:
        i,j = cell["row"],cell["column"]
        for n in names:
            m = cell["channels"].get(n)
            if not m or not m[evidence] or m[target+"_rms"]<.75 or not orders:
                continue
            active[n][i,j] = True
            spec = 2*np.fft.rfft(m[waveform])/bins
            coeff[n][i,j] = spec[orders]
    eligible = np.zeros(shape,dtype=bool)
    nodes = {}
    for n in names:
        eligible |= active[n]
        nodes[n] = [restoration_coefficient_nodes(coeff[n][:,:,k],active[n],backend=backend)
                    for k in range(len(orders))]
    report["eligible_cells"] = int(eligible.sum())
    if not eligible.any():
        return result,report
    if not strength_percent:
        report["status"] = "no_changes"
        return result,report
    for cell in diagnosis["cells"]:
        i,j = cell["row"],cell["column"]
        if not eligible[i,j]:
            continue
        y0,y1,x0,x1 = cell["bounds"]
        for top in range(y0,y1,128):
            bottom = min(y1,top+128)
            iy,wy = _axis_weights(top,bottom,y0,y1)
            phases = [np.exp(2j*np.pi*k*np.arange(top,bottom)/period) for k in orders]
            for left in range(x0,x1,512):
                right = min(x1,left+512)
                ix,wx = _axis_weights(left,right,x0,x1)
                sl = (slice(top,bottom),slice(left,right))
                allowed = np.ones((bottom-top,right-left),dtype=bool)
                if protected_mask is not None:
                    allowed &= ~protected_mask[sl]
                if selection_mask is not None:
                    allowed &= selection_mask[sl]
                if image.ndim==3 and image.shape[2]==4:
                    allowed &= image[sl][:,:,3]>0
                if not allowed.any():
                    continue
                fields = {n:np.zeros(allowed.shape) for n in ("luma","red_green","blue_green")}
                for n in names:
                    if active[n][i,j]:
                        fields[n] = restoration_wave_field(
                            [grid[2*i:2*i+3,2*j:2*j+3] for grid in nodes[n]],
                            iy,ix,wy,wx,phases,backend=backend)
                Y,U,V = (fields[n] for n in ("luma","red_green","blue_green"))
                if image.ndim==2:
                    shift = Y[:,:,None]
                    src = image[sl][:,:,None]
                    dst = result[sl][:,:,None]
                else:
                    G = Y-.2126*U-.0722*V
                    shift = np.stack((G+U,G,G+V),axis=2)
                    src = image[sl][:,:,:3]
                    dst = result[sl][:,:,:3]
                shift *= strength_percent/100
                values = src.astype(float)
                headroom = np.where(shift>=0,values,255-values)
                absolute = np.abs(shift)
                # Count writable pixels where the configured cap, rather than
                # available RGB headroom alone, actually restricts the vector.
                capped = np.minimum(1.,max_shift/np.maximum(absolute.max(axis=2),1e-12))
                headroom_scale = np.minimum(1.,np.where(absolute>1e-12,
                    headroom/np.maximum(absolute,1e-12),1.).min(axis=2))
                report["shift_limited_pixels"] += int(np.count_nonzero(
                    allowed & (capped < headroom_scale-1e-9)))
                ratios = np.where(absolute>1e-12,
                    np.minimum(headroom,max_shift)/np.maximum(absolute,1e-12),1.)
                delta = np.rint(shift*np.minimum(1.,ratios.min(axis=2))[:,:,None]).astype(np.int16)
                delta[~allowed] = 0
                dst[:] = (src.astype(np.int16)-delta).astype(np.uint8)
                report["changed_pixels"] += int(np.count_nonzero(np.any(delta!=0,axis=2)))
                report["max_applied_shift"] = max(report["max_applied_shift"],int(np.abs(delta).max()))
    if not report["changed_pixels"]:
        report["status"] = "no_changes"
        return result,report
    after = diagnose_periodic_profile(result,**options)
    gains = []
    regressions = []
    for old,new in zip(diagnosis["cells"],after["cells"]):
        i,j = old["row"],old["column"]
        region = dict(row=i,column=j,bounds=old["bounds"],channels={})
        for n in names:
            if not active[n][i,j]:
                continue
            a,b = old["channels"][n],new["channels"].get(n)
            if b is None:
                regressions.append(True)
                continue
            key = target+"_rms"
            gain = a[key]-b[key]
            gains.append(gain)
            regressions.append(gain<-.05 or (mode=="remaining" and
                               b["modeled_rms"]-a["modeled_rms"]>.25))
            region["channels"][n] = dict(before_rms=a[key],after_rms=b[key],
                reduction_percent=100*gain/a[key],
                modeled_before_rms=a["modeled_rms"],modeled_after_rms=b["modeled_rms"],
                full_before_rms=a["full_rms"],full_after_rms=b["full_rms"],
                remaining_before_rms=a["remaining_rms"],remaining_after_rms=b["remaining_rms"])
        if region["channels"]:
            report["regions"].append(region)
    if any(regressions) or not any(g>=.1 for g in gains):
        report.update(status="rejected_by_measurement",changed_pixels=0,
                      max_applied_shift=0,shift_limited_pixels=0,regions=[])
        return image.copy(),report
    report["status"] = "preview_ready"
    if refine_persistent:
        from .restoration_band_profile_refine import refine_full_profile
        return refine_full_profile(image,result,report,after,options=options,
            correct_luma=correct_luma,correct_chroma=correct_chroma,
            protected_mask=protected_mask,selection_mask=selection_mask)
    return result,report
