"""CPU-only composition of a cached same-size neural result."""
from .restoration_masks import preserve_protected


def blend_ai_result(source, neural, intensity, protection=None):
    """Mix RGB from the current input and neural result, retaining input alpha."""
    import numpy as np
    if type(intensity) is not int or not 0 <= intensity <= 100:
        raise ValueError("Intensidade deve estar entre 0 e 100.")
    if (source.shape != neural.shape or source.ndim != 3
            or source.shape[2] not in (3,4)
            or source.dtype != np.uint8 or neural.dtype != np.uint8):
        raise ValueError("Imagens incompatíveis para composição.")
    output = source.copy()
    if intensity:
        for y in range(0, source.shape[0], 128):
            a = source[y:y+128, :, :3].astype(np.uint16)
            b = neural[y:y+128, :, :3].astype(np.uint16)
            output[y:y+128, :, :3] = (a * (100-intensity) + b * intensity + 50) // 100
        if source.shape[2] == 4:
            invisible = source[:,:,3] == 0
            output[invisible] = source[invisible]
    return preserve_protected(source, output, protection)
