"""Read-only geometry proposal for narrow horizontal periodic damage."""
from __future__ import annotations

import math

from .restoration_band_diagnostics import diagnose_horizontal_bands


def propose_band_mask(image, *, period, margin=0, width=None,
                      protected_mask=None, strips=8, min_period=3.,
                      max_period=128.):
    """Return (geometry, writable, report), without changing the input.

    A width override changes the supported interval, not its center.
    Protected/transparent pixels remain in the proposed geometry but cannot
    be written. Future reconstruction must exclude the entire geometry
    from its reference samples. The proposal always needs visual review.
    """
    import numpy as np

    if (isinstance(period,(bool,np.bool_))
            or not isinstance(period,(int,float,np.integer,np.floating))
            or not math.isfinite(period) or not 3 <= period <= 256):
        raise ValueError("Invalid period")
    if type(margin) is not int or not 0 <= margin <= 3:
        raise ValueError("Expected margin from 0 to 3 pixels")
    if width is not None and (isinstance(width,(bool,np.bool_))
            or not isinstance(width,(int,float,np.integer,np.floating))
            or not math.isfinite(width) or not 1 <= width <= 12):
        raise ValueError("Expected width from 1 to 12 pixels")
    diagnosis = diagnose_horizontal_bands(
        image, strips=strips, excluded_mask=protected_mask,
        min_period=min_period, max_period=max_period)
    h,w = image.shape[:2]
    geometry = np.zeros((h,w),dtype=bool)
    report = dict(status="review_required", reason="", period=float(period),
                  width_px=None, center_px=None, geometry_pixels=0,
                  writable_pixels=0, coverage_percent=0., writable_percent=0.,
                  line_count=0, supported_strips=0)
    matches = [c for c in diagnosis["candidates"]
               if abs(c["period"]-period) <= max(.15,.01*period)]
    def unavailable(reason):
        report["status"] = "unavailable"
        report["reason"] = reason
        return geometry,geometry.copy(),report
    if len(matches) != 1:
        return unavailable("unsupported_or_ambiguous_period")
    candidate = matches[0]
    period = candidate["period"]
    center = candidate["profile_center_px"]
    estimated = candidate["profile_width_px"]
    if center is None or estimated is None:
        return unavailable("undetermined_narrow_profile")
    selected_width = float(estimated if width is None else width)+2*margin
    report.update(period=period,width_px=selected_width,center_px=center,
                  supported_strips=len(candidate["strip_indices"]))
    # The classical manual 10% guard is unchanged. This dedicated proposal
    # permits up to 35%, but retains at least 65% potential context.
    if not 1 <= selected_width <= min(12.,period*.35):
        return unavailable("width_limit")
    distance = (np.arange(h)-center+period/2)%period-period/2
    rows = np.abs(distance) <= selected_width/2
    edges = np.linspace(0,w,strips+1,dtype=int)
    for i in candidate["strip_indices"]:
        geometry[:,edges[i]:edges[i+1]] = rows[:,None]
    count = int(geometry.sum())
    if count > .35*h*w:
        geometry.fill(False)
        return unavailable("coverage_limit")
    if not count:
        return unavailable("empty_geometry")
    writable = geometry.copy()
    if protected_mask is not None:
        writable &= ~protected_mask
    if image.ndim == 3 and image.shape[2] == 4:
        writable &= image[:,:,3]>0
    writable_count = int(writable.sum())
    report.update(geometry_pixels=count,writable_pixels=writable_count,
                  coverage_percent=100*count/(h*w),
                  writable_percent=100*writable_count/(h*w),
                  line_count=int(np.count_nonzero(rows & ~np.r_[False,rows[:-1]])))
    if not writable_count:
        report.update(status="unavailable",reason="no_writable_pixels")
    return geometry,writable,report
