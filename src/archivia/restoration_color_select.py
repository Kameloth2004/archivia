"""Bounded RGB similarity selection, independent of Qt and neural models."""
import math


def select_color(source, x, y, *, tolerance=24, radius=64, connected=True):
    """Return a boolean mask, using Euclidean RGB distance from a fixed seed.

    Search is limited to a circular radius in original image pixels.
    Fully transparent pixels are excluded, including from connectivity.
    Four-connected mode cannot cross dissimilar or transparent pixels.
    """
    import numpy as np
    import cv2

    if (not isinstance(source,np.ndarray) or source.ndim != 3
            or source.shape[2] not in (3,4) or source.dtype != np.uint8
            or not 0 < source.shape[0]*source.shape[1] <= 8_000_000):
        raise ValueError("Imagem RGB/RGBA inválida.")
    if type(tolerance) is not int or not 0 <= tolerance <= 255:
        raise ValueError("Tolerância deve estar entre 0 e 255.")
    if type(radius) is not int or not 1 <= radius <= 512:
        raise ValueError("Raio deve estar entre 1 e 512 pixels.")
    if type(connected) is not bool:
        raise ValueError("Modo de conectividade inválido.")
    h,w = source.shape[:2]
    if not (math.isfinite(x) and math.isfinite(y) and 0 <= x < w and 0 <= y < h):
        raise ValueError("Amostra fora da imagem.")
    x,y = int(x),int(y)
    if source.shape[2] == 4 and source[y,x,3] == 0:
        raise ValueError("Selecione um pixel visível.")
    left,right = max(0,x-radius),min(w,x+radius+1)
    top,bottom = max(0,y-radius),min(h,y+radius+1)
    crop = source[top:bottom,left:right]
    seed = source[y,x,:3].astype(np.int32)
    delta = crop[:,:,:3].astype(np.int32)-seed
    yy,xx = np.ogrid[top:bottom,left:right]
    match = (np.sum(delta*delta,axis=2) <= tolerance*tolerance)
    match &= (xx-x)**2+(yy-y)**2 <= radius*radius
    if source.shape[2] == 4:
        match &= crop[:,:,3] > 0
    if connected:
        binary = np.ascontiguousarray(match,dtype=np.uint8)
        cv2.floodFill(binary,None,(x-left,y-top),2,loDiff=0,upDiff=0,flags=4)
        match = binary == 2
    result = np.zeros((h,w),dtype=bool)
    result[top:bottom,left:right] = match
    return result


def merge_selection(current, selection, *, erase=False, excluded=None):
    """Merge once without changing inputs; exclusions remain untouched."""
    import numpy as np
    if not isinstance(selection,np.ndarray) or selection.ndim != 2 or selection.dtype != np.bool_:
        raise ValueError("Seleção inválida.")
    for item in (current,excluded):
        if item is not None and (not isinstance(item,np.ndarray)
                or item.shape != selection.shape or item.dtype != np.bool_):
            raise ValueError("Máscara incompatível.")
    if type(erase) is not bool:
        raise ValueError("Operação inválida.")
    allowed = selection if excluded is None else selection & ~excluded
    result = np.zeros_like(selection) if current is None else current.copy()
    result[allowed] = not erase
    return result
