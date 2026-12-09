"""Independent upscale output, with no session or GUI dependencies."""
from .restoration_ai import MAX_OUTPUT_PIXELS


def prepare_upscale(source, neural, factor, protection=None):
    """Keep the neural dimensions; replicate protected input pixels and alpha."""
    import numpy as np
    if type(factor) is not int or factor not in (2,4):
        raise ValueError("Fator de ampliação inválido.")
    if (source.ndim != 3 or source.shape[2] not in (3,4)
            or source.dtype != np.uint8 or neural.dtype != np.uint8
            or neural.shape != (source.shape[0]*factor, source.shape[1]*factor, source.shape[2])
            or neural.shape[0]*neural.shape[1] > MAX_OUTPUT_PIXELS):
        raise ValueError("Dimensões de ampliação incompatíveis.")
    if protection is not None and (protection.dtype != np.bool_ or protection.shape != source.shape[:2]):
        raise ValueError("Máscara de proteção incompatível.")
    result = neural.copy()
    # Work on strided views so no full-size expanded reference/mask is needed.
    for y in range(factor):
        for x in range(factor):
            view = result[y::factor, x::factor]
            if source.shape[2] == 4:
                view[:,:,3] = source[:,:,3]
                invisible = source[:,:,3] == 0
                view[invisible] = source[invisible]
            if protection is not None:
                view[protection] = source[protection]
    return result
