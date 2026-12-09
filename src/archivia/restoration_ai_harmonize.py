"""Conservative local color matching for reconstructed RGB/RGBA regions."""
from .restoration_ai import MAX_INPUT_PIXELS

# Bound work for photos with extremely fragmented masks.
MAX_COMPONENT_PIXELS = 65_536
MAX_REFERENCE_WORK = 32_000_000
MAX_COMPONENTS = 4096


def harmonize_local(source, neural, mask, *, strength=80, radius=8,
                    luminosity=True, chroma=True, reference_excluded=None):
    """Return (RGB/RGBA result, scalar statistics).

    A robust Lab offset is estimated separately for each small connected
    component using original, unmasked neighboring pixels and the inner
    boundary of the neural reconstruction. Never replace texture with a
    flat reference color, and never write outside the effective mask.
    Large components, scarce context and excessive work are skipped.
    """
    import numpy as np
    import cv2

    if (not isinstance(source,np.ndarray) or not isinstance(neural,np.ndarray)
            or source.ndim != 3 or source.shape[2] not in (3,4)
            or source.shape != neural.shape or source.dtype != np.uint8
            or neural.dtype != np.uint8
            or not 0 < source.shape[0]*source.shape[1] <= MAX_INPUT_PIXELS
            or not isinstance(mask,np.ndarray) or mask.shape != source.shape[:2]
            or mask.dtype != np.bool_):
        raise ValueError("Imagem ou máscara incompatível.")
    if reference_excluded is not None and (
            not isinstance(reference_excluded,np.ndarray)
            or reference_excluded.shape != mask.shape or reference_excluded.dtype != np.bool_):
        raise ValueError("Exclusão de referência incompatível.")
    if type(strength) is not int or not 0 <= strength <= 100:
        raise ValueError("Intensidade cromática inválida.")
    if type(radius) is not int or not 1 <= radius <= 32:
        raise ValueError("Margem cromática inválida.")
    if type(luminosity) is not bool or type(chroma) is not bool:
        raise ValueError("Canais cromáticos inválidos.")
    allowed = mask.copy()
    if source.shape[2] == 4:
        allowed &= source[:,:,3] > 0
    result = source.copy()
    result[:,:,:3][allowed] = neural[:,:,:3][allowed]
    stats = dict(harmonized_regions=0,harmonization_skipped=0)
    if not strength or not (luminosity or chroma) or not allowed.any():
        return result,stats
    # Count first without per-component statistics. A highly fragmented
    # 8 MP mask can otherwise allocate large per-label/per-thread stats
    # before the processing limit is reached. Preserve the raw reconstruction
    # rather than partially correcting an arbitrarily ordered subset.
    binary_mask = allowed.astype(np.uint8)
    count, labels = cv2.connectedComponents(binary_mask, connectivity=8)
    del labels
    if count - 1 > MAX_COMPONENTS:
        stats["harmonization_skipped"] = count - 1
        return result,stats
    count,labels,boxes,_ = cv2.connectedComponentsWithStats(
        binary_mask, connectivity=8)
    del binary_mask
    valid = ~mask
    if reference_excluded is not None:
        valid &= ~reference_excluded
    if source.shape[2] == 4:
        valid &= source[:,:,3] > 0
    h,w = mask.shape
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*radius+1,2*radius+1))
    inner_kernel = np.ones((3,3),dtype=np.uint8)
    work = 0
    # Skip excessive fragmentation rather than monopolizing the editor.
    for identifier in range(1,count):
        x,y,bw,bh,area = map(int,boxes[identifier])
        if area > MAX_COMPONENT_PIXELS:
            stats["harmonization_skipped"] += 1
            continue
        top,bottom = max(0,y-radius),min(h,y+bh+radius)
        left,right = max(0,x-radius),min(w,x+bw+radius)
        cost = (bottom-top)*(right-left)
        if work+cost > MAX_REFERENCE_WORK:
            stats["harmonization_skipped"] += count-identifier
            return result,stats
        work += cost
        sl = (slice(top,bottom),slice(left,right))
        region = labels[sl] == identifier
        binary = region.astype(np.uint8)
        ring = cv2.dilate(binary,kernel).astype(bool) & valid[sl]
        if int(ring.sum()) < 8:
            stats["harmonization_skipped"] += 1
            continue
        inner = region & ~cv2.erode(binary,inner_kernel,
            borderType=cv2.BORDER_CONSTANT,borderValue=0).astype(bool)
        # Float OpenCV Lab: L in [0,100], a/b signed.
        source_lab = cv2.cvtColor(source[sl][:,:,:3].astype(np.float32)/255,
                                  cv2.COLOR_RGB2Lab)
        neural_lab = cv2.cvtColor(neural[sl][:,:,:3].astype(np.float32)/255,
                                  cv2.COLOR_RGB2Lab)
        delta = np.median(source_lab[ring],axis=0)-np.median(neural_lab[inner],axis=0)
        # Cap shifts to avoid severe recoloring at true image boundaries.
        delta = np.clip(delta,(-15,-12,-12),(15,12,12)).astype(np.float32)
        if not luminosity:
            delta[0] = 0
        if not chroma:
            delta[1:] = 0
        delta *= strength/100
        if np.max(np.abs(delta)) < .05:
            continue
        adjusted = neural_lab[region] + delta
        adjusted[:,0] = np.clip(adjusted[:,0],0,100)
        adjusted[:,1:] = np.clip(adjusted[:,1:],-127,127)
        rgb = cv2.cvtColor(adjusted.reshape(-1,1,3),cv2.COLOR_Lab2RGB).reshape(-1,3)
        result[sl][:,:,:3][region] = np.clip(np.rint(rgb*255),0,255).astype(np.uint8)
        stats["harmonized_regions"] += 1
    return result,stats
