"""Prepare authorized inpainting regions and compose same-size results."""
from .restoration_ai import MAX_INPUT_PIXELS


def prepare_mask(source, damage, protection=None, *, expansion=0):
    import numpy as np
    import cv2
    if (source.ndim != 3 or source.shape[2] not in (3,4)
            or source.dtype != np.uint8 or not 0 < source.shape[0]*source.shape[1] <= MAX_INPUT_PIXELS):
        raise ValueError("Imagem RGB/RGBA incompatível.")
    shape = source.shape[:2]
    if damage is None or damage.shape != shape or damage.dtype != np.bool_:
        raise ValueError("Selecione a região danificada.")
    if protection is not None and (protection.shape != shape or protection.dtype != np.bool_):
        raise ValueError("Máscara de proteção incompatível.")
    if type(expansion) is not int or not 0 <= expansion <= 20:
        raise ValueError("Expansão inválida.")
    effective = damage.copy()
    if expansion:
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*expansion+1,2*expansion+1))
        effective = cv2.dilate(effective.astype(np.uint8),kernel).astype(bool)
    if protection is not None:
        effective &= ~protection
    if source.shape[2] == 4:
        effective &= source[:,:,3] > 0
    if not effective.any():
        raise ValueError("Nenhuma região visível e desprotegida para reconstruir.")
    if effective.all():
        raise ValueError("Mantenha alguma região de contexto sem máscara.")
    return effective


def context_bounds(mask, margin=128):
    """Return y0,y1,x0,x1; None margin means full frame."""
    import numpy as np
    if mask.ndim != 2 or mask.dtype != np.bool_ or not mask.any():
        raise ValueError("Máscara vazia ou inválida.")
    h,w = mask.shape
    if margin is None:
        return 0,h,0,w
    if type(margin) is not int or margin not in (64,128,256):
        raise ValueError("Margem inválida.")
    rows = np.flatnonzero(mask.any(axis=1))
    cols = np.flatnonzero(mask.any(axis=0))
    return (max(0,int(rows[0])-margin),min(h,int(rows[-1])+1+margin),
            max(0,int(cols[0])-margin),min(w,int(cols[-1])+1+margin))


def compose_inpainting(source, neural, mask, *, intensity=100, feather=0):
    """Blend only inside the authorized mask; retain alpha and external bytes."""
    import numpy as np
    import cv2
    if (source.shape != neural.shape or source.dtype != np.uint8
            or neural.dtype != np.uint8 or source.ndim != 3
            or source.shape[2] not in (3,4)
            or mask.shape != source.shape[:2] or mask.dtype != np.bool_):
        raise ValueError("Dimensões ou tipos incompatíveis.")
    if type(intensity) is not int or not 0 <= intensity <= 100:
        raise ValueError("Intensidade inválida.")
    if type(feather) is not int or not 0 <= feather <= 20:
        raise ValueError("Suavização inválida.")
    allowed = mask.copy()
    if source.shape[2] == 4:
        allowed &= source[:,:,3] > 0
    result = source.copy()
    if not intensity or not allowed.any():
        return result
    if feather:
        # Padding also gives a defined distance for selections touching an edge.
        padded = np.pad(allowed.astype(np.uint8),1,mode="constant")
        distance = cv2.distanceTransform(padded,cv2.DIST_L2,5)[1:-1,1:-1]
        weights = np.minimum(distance/feather,1.0)
    else:
        weights = None
    for y in range(0,source.shape[0],128):
        sl = slice(y,y+128)
        sel = allowed[sl]
        if not sel.any():
            continue
        a = source[sl,:,:3][sel].astype(np.float32)
        b = neural[sl,:,:3][sel].astype(np.float32)
        weight = intensity/100 if weights is None else weights[sl][sel,None]*(intensity/100)
        result[sl,:,:3][sel] = np.clip(np.rint(a+(b-a)*weight),0,255).astype(np.uint8)
    return result
