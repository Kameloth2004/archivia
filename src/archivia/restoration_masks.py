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


def reference_overlay(mask, reference, protection=None):
    """Show disjoint damage and reference selections in red and cyan."""
    import numpy as np
    if mask is None and reference is None and protection is None:
        raise ValueError("At least one mask required")
    shape = next(item.shape for item in (mask, reference, protection) if item is not None)
    rgba = np.zeros((*shape, 4), dtype=np.uint8)
    if mask is not None:
        rgba[mask] = (255, 65, 40, 150)
    if reference is not None:
        rgba[reference] = (0, 210, 230, 150)
    if protection is not None:
        rgba[protection] = (70, 200, 75, 140)
    return rgba


def prepare_reference_masks(source, mask, reference, *, localized):
    """Validate visible selections for reference-based color corrections."""
    import numpy as np
    shape = source.shape[:2]
    visible = source[:,:,3] > 0 if source.shape[2] == 4 else np.ones(shape, dtype=bool)
    if reference is None or reference.shape != shape or reference.dtype != np.bool_:
        raise ValueError("Selecione uma região de referência.")
    ref = reference & visible
    if ref.sum() < 16:
        raise ValueError("A referência precisa de pelo menos 16 pixels visíveis.")
    if not localized:
        return {"reference_mask": ref}
    if mask is None or mask.shape != shape or mask.dtype != np.bool_:
        raise ValueError("Selecione a região da mancha.")
    target = mask & visible
    if target.sum() < 16:
        raise ValueError("A mancha precisa de pelo menos 16 pixels visíveis.")
    if (target & ref).any():
        raise ValueError("Mancha e referência não podem se sobrepor.")
    if target.mean() > .10:
        raise ValueError("Máscara acima de 10%. Reduza a seleção.")
    return {"mask": target, "reference_mask": ref}


def edit_stroke(mask, start, end, *, width=3, erase=False, horizontal=False):
    """Stamp a continuous pixel-space stroke, even between sparse mouse events."""
    x0, y0 = start
    x1, y1 = end
    if not all(math.isfinite(v) for v in (x0,y0,x1,y1)):
        raise ValueError("Invalid stroke")
    steps = max(1, math.ceil(max(abs(x1-x0), abs(y1-y0))))
    for i in range(steps+1):
        t = i / steps
        edit_mask(mask, x0+(x1-x0)*t, y0+(y1-y0)*t,
                  width=width, erase=erase, horizontal=horizontal)


def preserve_protected(source, result, protection):
    """Guarantee byte-identical protected pixels for every same-size filter."""
    import numpy as np
    if protection is None:
        return result
    if (protection.dtype != np.bool_ or protection.shape != source.shape[:2]
            or result.shape != source.shape or result.dtype != source.dtype):
        raise ValueError("Invalid protection or incompatible result")
    output = result.copy()
    output[protection] = source[protection]
    return output


def edit_shape(mask, start, end, *, shape, width=3, erase=False):
    """Apply one filled geometric selection in original image coordinates."""
    import numpy as np
    if not isinstance(mask,np.ndarray) or mask.ndim != 2 or mask.dtype != np.bool_:
        raise ValueError("Expected boolean mask")
    if shape not in ("line","rectangle","ellipse"):
        raise ValueError("Unknown selection shape")
    if type(width) is not int or not 1 <= width <= 99:
        raise ValueError("Invalid brush width")
    if not all(math.isfinite(v) for v in (*start,*end)):
        raise ValueError("Invalid selection coordinates")
    h,w = mask.shape
    if not h or not w:
        return
    x0,y0 = start
    x1,y1 = end
    x0,x1 = sorted((math.floor(x0),math.floor(x1)))
    y0,y1 = sorted((math.floor(y0),math.floor(y1)))
    if shape == "line":
        # Endpoints normally arrive clipped by the view.
        if any(abs(v)>max(h,w)*2+99 for v in (*start,*end)):
            raise ValueError("Line endpoints outside supported bounds")
        edit_stroke(mask,start,end,width=width,erase=erase)
        return
    left,right = max(0,x0),min(w,x1+1)
    top,bottom = max(0,y0),min(h,y1+1)
    if left >= right or top >= bottom:
        return
    region = mask[top:bottom,left:right]
    if shape == "rectangle":
        region[:] = not erase
    else:
        rx,ry = (x1-x0+1)/2,(y1-y0+1)/2
        cx,cy = x0+rx,y0+ry
        yy,xx = np.ogrid[top:bottom,left:right]
        selected = ((xx+.5-cx)/rx)**2+((yy+.5-cy)/ry)**2 <= 1
        region[selected] = not erase
