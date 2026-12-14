"""Compare periodic residuals on identical spatial grids; never modify inputs."""
from __future__ import annotations
from .restoration_band_profile import diagnose_periodic_profile


def compare_periodic_residuals(original, corrected, *, period, orders=(1,2,3),
                               excluded_mask=None, columns=8, max_rows=8,
                               backend="auto"):
    """Map measured amplitude, phase and residual RMS before/after.

    Reuses the established profile diagnostic. A weak residual is not proof
    of remaining damage; phase is reported only above the amplitude floor.
    """
    import numpy as np

    if (not isinstance(original,np.ndarray) or not isinstance(corrected,np.ndarray)
            or original.shape!=corrected.shape or original.dtype!=corrected.dtype):
        raise ValueError("Expected matching original and corrected arrays")
    if (not isinstance(orders,(tuple,list)) or not orders
            or len(set(orders))!=len(orders)):
        raise ValueError("Expected nonempty unique harmonic orders")
    options=dict(period=period,modeled_orders=orders,excluded_mask=excluded_mask,
                 columns=columns,max_rows=max_rows,backend=backend)
    before=diagnose_periodic_profile(original,**options)
    after=diagnose_periodic_profile(corrected,**options)
    result=dict(period=float(period),rows=before["rows"],columns=columns,
                orders=list(orders),cells=[],status="insufficient_context")
    for old,new in zip(before["cells"],after["cells"]):
        cell=dict(row=old["row"],column=old["column"],bounds=old["bounds"],
                  channels={})
        for name,a in old["channels"].items():
            b=new["channels"].get(name)
            if b is None:
                continue
            n=len(a["profile"])
            sa=2*np.fft.rfft(a["profile"])/n
            sb=2*np.fft.rfft(b["profile"])/n
            harmonics=[]
            for k in orders:
                aa,ab=float(abs(sa[k])),float(abs(sb[k]))
                harmonics.append(dict(order=k,before_amplitude=aa,after_amplitude=ab,
                    before_phase_rad=float(np.angle(sa[k])) if aa>=.75 else None,
                    after_phase_rad=float(np.angle(sb[k])) if ab>=.75 else None))
            ar,br=a["full_rms"],b["full_rms"]
            cell["channels"][name]=dict(before_rms=ar,after_rms=br,
                before_supported=a["supported"],after_supported=b["supported"],
                reduction_percent=100*(ar-br)/ar if ar>=.75 else None,
                harmonics=harmonics)
        result["cells"].append(cell)
    measured=[c for c in result["cells"] if "luma" in c["channels"]]
    if measured:
        result["status"]="review_required"
    # Rank only supported residuals; low-evidence measurements remain visible.
    result["hotspots"]=[dict(row=c["row"],column=c["column"],bounds=c["bounds"],
        after_rms=c["channels"]["luma"]["after_rms"],
        before_rms=c["channels"]["luma"]["before_rms"])
        for c in sorted(measured,key=lambda c:c["channels"]["luma"]["after_rms"],reverse=True)
        if c["channels"]["luma"]["after_supported"]]
    result["measured_cells"]=len(measured)
    return result
