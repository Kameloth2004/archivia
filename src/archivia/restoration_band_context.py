"""Bounded classical reconstruction of reviewed horizontal damage geometry."""
from __future__ import annotations

from .restoration_band_diagnostics import MAX_PIXELS


def _directional_estimate(image, geometry, protected, rgb, ys, xs, a, b, weight, vertical):
    """Match short RGB patches across the band; keep vertical on weak evidence."""
    import numpy as np

    w = image.shape[1]
    estimate = vertical.copy()

    def patch_cost(left, right):
        valid = (left >= 1) & (right >= 1) & (left < w-1) & (right < w-1)
        cost = np.zeros(len(xs),dtype=np.float32)
        for offset in (-1,0,1):
            u = np.clip(left+offset,0,w-1)
            v = np.clip(right+offset,0,w-1)
            valid &= ~geometry[a,u] & ~geometry[b,v]
            if protected is not None:
                valid &= ~protected[a,u] & ~protected[b,v]
            if image.ndim == 3 and image.shape[2] == 4:
                valid &= (image[a,u,3]>0) & (image[b,v,3]>0)
            difference = np.abs(rgb[a,u].astype(np.float32)-rgb[b,v].astype(np.float32))
            cost += difference if image.ndim == 2 else difference.mean(axis=1)
        return cost/3,valid

    baseline, valid = patch_cost(xs,xs)
    active = valid & (baseline >= 8.)
    best = baseline.copy()
    used = np.zeros(len(xs),dtype=bool)
    if not active.any():
        return estimate,used
    for slope in (-.5,.5,-1.,1.,-2.,2.):
        left = xs-np.rint(slope*(ys-a)).astype(np.int32)
        right = xs+np.rint(slope*(b-ys)).astype(np.int32)
        cost, valid = patch_cost(left,right)
        cost += .5*abs(slope)
        better = active & valid & (cost < best) & (baseline-cost >= np.maximum(4.,.25*baseline))
        if not better.any():
            continue
        lo = rgb[a[better],left[better]].astype(np.float32)
        hi = rgb[b[better],right[better]].astype(np.float32)
        estimate[better] = lo+weight[better]*(hi-lo)
        best[better] = cost[better]
        used[better] = True
    return estimate,used


def reconstruct_band_context(image, geometry, *, writable_mask=None,
                             protected_mask=None, strength_percent=100,
                             max_width=12, direction="vertical"):
    """Return a new image and scalar report using vertical or adaptive interpolation.

    Geometry is the complete reviewed damage, including non-writable holes.
    Only original, unmasked, visible and unprotected endpoints are sampled.
    Runs without both valid endpoints or wider than max_width are skipped.
    The separate writable mask may restrict, but never enlarge, geometry.
    Adaptive mode compares six bounded slopes using three-pixel RGB patches.
    It requires valid vertical endpoints and falls back to vertical when
    directional evidence is weak. No model, I/O or input mutation.
    """
    import numpy as np

    if (not isinstance(image,np.ndarray) or image.dtype != np.uint8
            or image.ndim not in (2,3)
            or (image.ndim == 3 and image.shape[2] not in (3,4))):
        raise ValueError("Expected uint8 grayscale, RGB or RGBA image")
    h,w = image.shape[:2]
    if not 0 < h*w <= MAX_PIXELS:
        raise ValueError("Invalid image size")
    for name,mask in (("geometry",geometry),("writable",writable_mask),
                      ("protected",protected_mask)):
        if mask is None and name != "geometry":
            continue
        if (not isinstance(mask,np.ndarray) or mask.dtype != np.bool_
                or mask.shape != (h,w)):
            raise ValueError("Invalid " + name + " mask")
    if type(strength_percent) is not int or not 0 <= strength_percent <= 100:
        raise ValueError("Expected intensity from 0 to 100 percent")
    if type(max_width) is not int or not 1 <= max_width <= 12:
        raise ValueError("Expected maximum width from 1 to 12 pixels")
    if direction not in ("vertical", "adaptive"):
        raise ValueError("Expected vertical or adaptive direction")
    count = int(geometry.sum())
    if count > .35*h*w:
        raise ValueError("Damage geometry exceeds 35 percent; review required")
    if writable_mask is not None and np.any(writable_mask & ~geometry):
        raise ValueError("Writable mask exceeds reviewed geometry")

    allowed = geometry.copy() if writable_mask is None else writable_mask.copy()
    if protected_mask is not None:
        allowed &= ~protected_mask
    if image.ndim == 3 and image.shape[2] == 4:
        allowed &= image[:,:,3] > 0
    selected = int(allowed.sum())
    result = image.copy()
    report = dict(method="adaptive_context" if direction == "adaptive" else "vertical_context",
                  strength_percent=strength_percent,
                  directional_pixels=0,
                  geometry_pixels=count,writable_pixels=selected,
                  excluded_pixels=count-selected,reconstructed_pixels=0,
                  skipped_pixels=0,changed_pixels=0)
    if not selected or strength_percent == 0:
        return result,report

    # The halo contains both immediate endpoints of any admissible run.
    # Tiles cap working memory even for very wide or tall images.
    halo = max_width+1
    rgb = image if image.ndim == 2 else image[:,:,:3]
    destination = result if image.ndim == 2 else result[:,:,:3]
    for y0 in range(0,h,128):
        y1 = min(h,y0+128)
        top,bottom = max(0,y0-halo),min(h,y1+halo)
        local_rows = np.arange(top,bottom,dtype=np.int32)[:,None]
        core = slice(y0-top,y1-top)
        for x0 in range(0,w,1024):
            x1 = min(w,x0+1024)
            ys,xs = np.nonzero(allowed[y0:y1,x0:x1])
            if not len(ys):
                continue
            damage = geometry[top:bottom,x0:x1]
            # Scan geometry, not the writable mask: protected damaged
            # pixels cannot become clean reference endpoints.
            above = np.maximum.accumulate(
                np.where(~damage,local_rows,-1),axis=0)[core]
            below = np.minimum.accumulate(
                np.where(~damage,local_rows,h)[::-1],axis=0)[::-1][core]
            a,b = above[ys,xs],below[ys,xs]
            ok = (a>=0) & (b<h) & (b-a-1<=max_width)
            ys,xs,a,b = ys[ok]+y0,xs[ok]+x0,a[ok],b[ok]
            if not len(ys):
                continue
            valid = np.ones(len(ys),dtype=bool)
            if protected_mask is not None:
                valid &= ~protected_mask[a,xs] & ~protected_mask[b,xs]
            if image.ndim == 3 and image.shape[2] == 4:
                valid &= (image[a,xs,3]>0) & (image[b,xs,3]>0)
            ys,xs,a,b = ys[valid],xs[valid],a[valid],b[valid]
            if not len(ys):
                continue
            lo = rgb[a,xs].astype(np.float32)
            hi = rgb[b,xs].astype(np.float32)
            original = rgb[ys,xs].astype(np.float32)
            weight = ((ys-a)/(b-a)).astype(np.float32)
            if image.ndim == 3:
                weight = weight[:,None]
            estimate = lo + weight*(hi-lo)
            if direction == "adaptive":
                estimate, used = _directional_estimate(
                    image, geometry, protected_mask, rgb, ys, xs, a, b, weight, estimate)
                report["directional_pixels"] += int(used.sum())
            adjusted = np.clip(np.rint(original+(strength_percent/100)*
                                      (estimate-original)),0,255).astype(np.uint8)
            changed = adjusted != rgb[ys,xs]
            if image.ndim == 3:
                changed = changed.any(axis=1)
            destination[ys,xs] = adjusted
            report["reconstructed_pixels"] += int(len(ys))
            report["changed_pixels"] += int(changed.sum())
    report["skipped_pixels"] = selected-report["reconstructed_pixels"]
    return result,report
