"""Mask editing in image pixel coordinates, independent of Qt."""
import math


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
    half = width // 2
    y0, y1 = max(0, y-half), min(h, y-half+width)
    if horizontal:
        mask[y0:y1, :] = not erase
    else:
        x0, x1 = max(0,x-half), min(w,x-half+width)
        mask[y0:y1,x0:x1] = not erase


def mask_overlay(mask):
    import numpy as np
    rgba = np.zeros((*mask.shape,4), dtype=np.uint8)
    rgba[mask] = (255, 65, 40, 150)
    return rgba
