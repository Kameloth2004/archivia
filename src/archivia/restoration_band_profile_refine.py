"""One optional, bounded refinement of the full periodic correction."""
from __future__ import annotations

from .restoration_band_profile import diagnose_periodic_profile


def refine_full_profile(source, first, report, after, *, options,
                        correct_luma, correct_chroma, protected_mask, selection_mask):
    """Keep the original preview unless a second pass improves measured residuals.

    Select supported persistent regions; taper the additional correction at
    their edges and enforce the original total RGB displacement cap.
    """
    import numpy as np
    from .restoration_band_correct_profile import preview_periodic_profile_correction

    summary=dict(status="no_targets",target_regions=0,additional_changed_pixels=0)
    report["refinement"]=summary
    if not correct_luma:
        return first,report
    targets=[c for c in after["cells"]
             if c["channels"].get("luma",{}).get("supported")
             and c["channels"]["luma"]["full_rms"]>=1.5]
    if not targets:
        return first,report
    summary["target_regions"]=len(targets)
    h,w=source.shape[:2]
    selected=np.zeros((h,w),dtype=bool)
    for c in targets:
        y0,y1,x0,x1=c["bounds"]
        selected[y0:y1,x0:x1]=True
    if selection_mask is not None:
        selected &= selection_mask
    strength=max(1,round(report["strength_percent"]*.5))
    second,second_report=preview_periodic_profile_correction(first,
        period=options["period"],modeled_orders=options["modeled_orders"],
        mode="full",strength_percent=strength,correct_luma=correct_luma,
        correct_chroma=correct_chroma,protected_mask=protected_mask,
        selection_mask=selected,columns=options["columns"],max_rows=options["max_rows"],
        max_shift=report["max_shift"],backend=options["backend"])
    if second_report["status"]!="preview_ready":
        summary["status"]=second_report["status"]
        return first,report
    # Fade only at the outer edges of the selected grid regions, preserving
    # continuity across neighbouring selected cells. No dependency on OpenCV.
    weights=np.zeros((h,w),dtype=np.float32)
    chosen={(c["row"],c["column"]) for c in targets}
    for c in targets:
        y0,y1,x0,x1=c["bounds"]
        i,j=c["row"],c["column"]
        fade=min(8,(y1-y0)//2,(x1-x0)//2)
        a=np.ones(y1-y0,dtype=np.float32)
        b=np.ones(x1-x0,dtype=np.float32)
        if fade:
            ramp=np.arange(fade,dtype=np.float32)/fade
            if (i-1,j) not in chosen: a[:fade]=ramp
            if (i+1,j) not in chosen: a[-fade:]=ramp[::-1]
            if (i,j-1) not in chosen: b[:fade]=ramp
            if (i,j+1) not in chosen: b[-fade:]=ramp[::-1]
        weights[y0:y1,x0:x1]=a[:,None]*b[None,:]
    weights[~selected]=0
    # Limit the additional vector relative to the initial source, not just
    # the first pass. Preserve relative RGB proportions while limiting.
    src=source[:,:,None] if source.ndim==2 else source[:,:,:3]
    base=first[:,:,None] if first.ndim==2 else first[:,:,:3]
    proposed=second[:,:,None] if second.ndim==2 else second[:,:,:3]
    initial=base.astype(np.int16)-src.astype(np.int16)
    extra=(proposed.astype(np.int16)-base.astype(np.int16))*weights[:,:,None]
    cap=report["max_shift"]
    room=np.where(extra>=0,cap-initial,cap+initial)
    ratio=np.where(np.abs(extra)>1e-12,room/np.maximum(np.abs(extra),1e-12),1.)
    extra=np.rint(extra*np.clip(ratio.min(axis=2),0.,1.)[:,:,None]).astype(np.int16)
    candidate=first.copy()
    dst=candidate[:,:,None] if candidate.ndim==2 else candidate[:,:,:3]
    dst[:]=(base.astype(np.int16)+extra).astype(np.uint8)
    count=int(np.count_nonzero(np.any(extra!=0,axis=2)))
    if not count:
        summary["status"]="no_changes"
        return first,report
    measured=diagnose_periodic_profile(candidate,**options)
    gains=[]
    lookup={(c["row"],c["column"]):c for c in measured["cells"]}
    for c in after["cells"]:
        key=(c["row"],c["column"])
        other=lookup[key]
        for name,m in c["channels"].items():
            n=other["channels"].get(name)
            if n is None or n["full_rms"]>m["full_rms"]+.05:
                summary["status"]="rejected_by_measurement"
                return first,report
            if key in chosen and name=="luma":
                gains.append(m["full_rms"]-n["full_rms"])
    if not gains or sum(gains)/len(gains)<.1:
        summary["status"]="rejected_by_measurement"
        return first,report
    for region in report["regions"]:
        cell=lookup[(region["row"],region["column"])]
        for name,m in region["channels"].items():
            n=cell["channels"][name]
            for component in ("modeled","full","remaining"):
                m[component+"_after_rms"]=n[component+"_rms"]
            m["after_rms"]=n["full_rms"]
            m["reduction_percent"]=100*(m["before_rms"]-m["after_rms"])/m["before_rms"]
    delta=dst.astype(np.int16)-src.astype(np.int16)
    report["changed_pixels"]=int(np.count_nonzero(np.any(delta!=0,axis=2)))
    report["max_applied_shift"]=int(np.abs(delta).max())
    # Keep first-pass cap count explicitly labelled; additional cap is separate.
    summary.update(status="accepted",additional_changed_pixels=count,
                   mean_target_rms_gain=float(sum(gains)/len(gains)),
                   final_pixels_at_cap=int(np.count_nonzero(np.any(np.abs(delta)==cap,axis=2))))
    return candidate,report
