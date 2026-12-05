"""Bounded classical reconstruction of reviewed horizontal damage geometry."""
from __future__ import annotations

from .restoration_band_diagnostics import MAX_PIXELS


def reconstruct_band_context(image, geometry, *, writable_mask=None,
                             protected_mask=None, strength_percent=100,
                             max_width=12):
    """Return a new image and scalar report using vertical RGB interpolation.

    Geometry is the complete reviewed damage, including non-writable holes.
    Only original, unmasked, visible and unprotected endpoints are sampled.
    Runs without both valid endpoints or wider than max_width are skipped.
    The separate writable mask may restrict, but never enlarge, geometry.
    No inpainting model, I/O or modification of the input is performed.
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
    report = dict(method="vertical_context",strength_percent=strength_percent,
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
