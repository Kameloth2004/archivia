"""Mask editing in image pixel coordinates, independent of Qt."""
import math


def brush_bounds(x, y, width):
    """Pixel-aligned bounds shared by the cursor and circular selection."""
    return int(x)-width//2, int(y)-width//2, width, width


def edit_mask(mask, x, y, *, width=3, erase=False, horizontal=False):
    import numpy as np
    if not isinstance(mask, np.ndarray) or mask.ndim != 2 or mask.dtype != np.bool_:
        raise ValueError("Expected boolean mask")
    if type(width) is not int or not 1 <= width <= 99:
        raise ValueError("Invalid brush width")
    if not math.isfinite(x) or not math.isfinite(y):
        raise ValueError("Invalid point")
    h, w = mask.shape
    if not (0 <= x < w and 0 <= y < h):
        return
    x, y = int(x), int(y)
    left, top, _, _ = brush_bounds(x, y, width)
    y0, y1 = max(0, top), min(h, top+width)
    if horizontal:
        mask[y0:y1, :] = not erase
    else:
        x0, x1 = max(0,left), min(w,left+width)
        yy, xx = np.ogrid[y0:y1, x0:x1]
        cx, cy = left + width/2, top + width/2
        disk = (xx + .5 - cx)**2 + (yy + .5 - cy)**2 <= (width/2)**2
        mask[y0:y1,x0:x1][disk] = not erase


def mask_overlay(mask):
    import numpy as np
    rgba = np.zeros((*mask.shape,4), dtype=np.uint8)
    rgba[mask] = (255, 65, 40, 150)
    return rgba
