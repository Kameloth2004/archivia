"""NumPy/OpenCV routines for tonal analysis and detail enhancement."""
import math


def _rgb(image):
    import numpy as np
    if (not isinstance(image, np.ndarray) or image.dtype != np.uint8
            or image.ndim != 3 or image.shape[2] != 3
            or not image.shape[0] or not image.shape[1]):
        raise ValueError("Expected nonempty uint8 RGB image")


def image_histograms(image):
    """Return 256-bin RGB and BT.601 luma counts; exclude alpha-zero pixels."""
    import numpy as np
    if not isinstance(image,np.ndarray) or image.ndim != 3 or image.shape[2] not in (3,4):
        raise ValueError("Expected RGB or RGBA image")
    _rgb(image[:,:,:3])
    rgb = image[:,:,:3]
    pixels = rgb[image[:,:,3]>0] if image.shape[2]==4 else rgb.reshape(-1,3)
    luma = np.rint(pixels.astype(np.float32) @ np.array([.299,.587,.114],dtype=np.float32)).astype(np.uint8)
    return {name: np.bincount(values,minlength=256)
            for name,values in (("R",pixels[:,0]),("G",pixels[:,1]),("B",pixels[:,2]),("Y",luma))}


def _apply_lut(image, lut, channel):
    _rgb(image)
    if type(channel) is not int or channel not in (0,1,2,3):
        raise ValueError("Invalid RGB channel")
    result = image.copy()
    if channel == 0:
        result[:] = lut[image]
    else:
        result[:,:,channel-1] = lut[image[:,:,channel-1]]
    return result


def adjust_levels(image, *, black=0, white=255, gamma=1.0,
                  output_black=0, output_white=255, channel=0):
    """Map input black/white and midtones to output endpoints."""
    import numpy as np
    for value in (black,white,output_black,output_white):
        if type(value) is not int or not 0 <= value <= 255:
            raise ValueError("Invalid level")
    if black >= white or output_black >= output_white or not math.isfinite(gamma) or not .1 <= gamma <= 5:
        raise ValueError("Invalid levels: black must precede white")
    normalized = np.clip((np.arange(256,dtype=np.float64)-black)/(white-black),0,1)
    lut = np.rint(output_black+(output_white-output_black)*normalized**(1/gamma)).astype(np.uint8)
    return _apply_lut(image,lut,channel)


def curve_lut(shadows=64, midtones=128, highlights=192, black=0, white=255):
    """Piecewise-linear monotone curve at five fixed input knots."""
    import numpy as np
    outputs = (black,shadows,midtones,highlights,white)
    if any(type(v) is not int or not 0 <= v <= 255 for v in outputs):
        raise ValueError("Invalid curve value")
    if any(a>b for a,b in zip(outputs,outputs[1:])):
        raise ValueError("Curve outputs must be nondecreasing")
    return np.rint(np.interp(np.arange(256),(0,64,128,192,255),outputs)).astype(np.uint8)


def adjust_curves(image, *, shadows=64, midtones=128, highlights=192,
                  black=0, white=255, channel=0):
    return _apply_lut(image,curve_lut(shadows,midtones,highlights,black,white),channel)


def sharpen_detail(image, *, amount=.5, radius=1.0, threshold=4, mask=None,
                   protected_mask=None):
    """Thresholded unsharp mask on luma; preserve unselected RGB exactly."""
    import cv2
    import numpy as np
    _rgb(image)
    for value,low,high in ((amount,0,2),(radius,.3,5),(threshold,0,50)):
        if not math.isfinite(value) or not low <= value <= high:
            raise ValueError("Invalid sharpening parameter")
    effective = np.ones(image.shape[:2],dtype=bool)
    for value,protect in ((mask,False),(protected_mask,True)):
        if value is not None:
            if value.shape != effective.shape or value.dtype != np.bool_:
                raise ValueError("Expected boolean selection")
            effective &= ~value if protect else value
    if not amount or not effective.any():
        return image.copy()
    rgb = image.astype(np.float32)
    luma = cv2.cvtColor(rgb,cv2.COLOR_RGB2GRAY)
    blurred = cv2.GaussianBlur(luma,(0,0),sigmaX=radius)
    detail = luma-blurred
    delta = amount*np.sign(detail)*np.maximum(np.abs(detail)-threshold,0)
    adjusted = np.clip(np.rint(rgb+delta[:,:,None]),0,255).astype(np.uint8)
    result = image.copy()
    result[effective] = adjusted[effective]
    return result


def _selection(image, mask, protected_mask):
    import numpy as np
    _rgb(image)
    selected = np.ones(image.shape[:2], dtype=bool)
    for value, invert in ((mask, False), (protected_mask, True)):
        if value is not None:
            if not isinstance(value, np.ndarray) or value.shape != selected.shape or value.dtype != np.bool_:
                raise ValueError("Expected boolean selection")
            selected &= ~value if invert else value
    return selected


def _bounded(value, low, high):
    if not math.isfinite(value) or not low <= value <= high:
        raise ValueError("Parameter outside allowed range")


def local_contrast(image, *, strength=.35, clip_limit=2.0, tiles=8,
                   mask=None, protected_mask=None):
    """Blend CLAHE on Lab lightness, retaining original pixels outside selection."""
    import cv2
    import numpy as np
    selected = _selection(image, mask, protected_mask)
    _bounded(strength, 0, 1)
    _bounded(clip_limit, 1, 8)
    if type(tiles) is not int or not 2 <= tiles <= 16:
        raise ValueError("Invalid tile count")
    result = image.copy()
    if strength == 0 or not selected.any():
        return result
    lab = cv2.cvtColor(image, cv2.COLOR_RGB2LAB)
    light = lab[:,:,0]
    if light.min() == light.max():
        return result
    enhanced = cv2.createCLAHE(clipLimit=float(clip_limit),
        tileGridSize=(min(tiles,image.shape[1]), min(tiles,image.shape[0]))).apply(light)
    lab[:,:,0] = np.clip(np.rint(light.astype(np.float32) +
        strength*(enhanced.astype(np.float32)-light)),0,255).astype(np.uint8)
    candidate = cv2.cvtColor(lab,cv2.COLOR_LAB2RGB)
    result[selected] = candidate[selected]
    return result


def selective_blur(image, *, strength=.5, radius=1.5,
                   mask=None, protected_mask=None):
    """Gaussian blur blended with original RGB within the selection."""
    import cv2
    import numpy as np
    selected = _selection(image, mask, protected_mask)
    _bounded(strength,0,1)
    _bounded(radius,.3,15)
    result = image.copy()
    if strength == 0 or not selected.any():
        return result
    blurred = cv2.GaussianBlur(image.astype(np.float32),(0,0),sigmaX=radius)
    source = image[selected].astype(np.float32)
    result[selected] = np.clip(np.rint(source+strength*(blurred[selected]-source)),0,255).astype(np.uint8)
    return result


def correct_uneven_lighting(image, *, strength=.5, scale=15.0, max_shift=30.0,
                            mask=None, protected_mask=None):
    """Estimate broad luma variation via a reduced-resolution Gaussian field.

    Scale is sigma as percent of the shorter image dimension; subtraction
    is centered on the median estimated field, with a bounded RGB offset.
    Real illumination and large subject features cannot be distinguished.
    """
    import cv2
    import numpy as np
    selected = _selection(image, mask, protected_mask)
    _bounded(strength,0,1)
    _bounded(scale,5,50)
    _bounded(max_shift,1,80)
    result = image.copy()
    if strength == 0 or not selected.any():
        return result
    h,w = image.shape[:2]
    gray = cv2.cvtColor(image,cv2.COLOR_RGB2GRAY).astype(np.float32)
    factor = min(1.0,256/max(h,w))
    sh,sw = max(1,round(h*factor)),max(1,round(w*factor))
    small = cv2.resize(gray,(sw,sh),interpolation=cv2.INTER_AREA)
    sigma = max(.5, min(sh,sw)*scale/100)
    field = cv2.GaussianBlur(small,(0,0),sigmaX=sigma)
    field = cv2.resize(field,(w,h),interpolation=cv2.INTER_LINEAR)
    offset = strength*np.clip(np.median(field)-field,-max_shift,max_shift)
    result[selected] = np.clip(np.rint(image[selected].astype(np.float32)+
        offset[selected,None]),0,255).astype(np.uint8)
    return result


def reduce_grain(image, *, strength=.5, radius=3, sensitivity=12.0,
                 mask=None, protected_mask=None):
    """Edge-aware bilateral smoothing of luma, with a bounded local blend."""
    import cv2
    import numpy as np
    selected = _selection(image, mask, protected_mask)
    _bounded(strength,0,1)
    _bounded(sensitivity,1,50)
    if type(radius) is not int or not 1 <= radius <= 7:
        raise ValueError("Invalid grain radius")
    result = image.copy()
    if strength == 0 or not selected.any():
        return result
    gray = cv2.cvtColor(image,cv2.COLOR_RGB2GRAY).astype(np.float32)
    smooth = cv2.bilateralFilter(gray,2*radius+1,float(sensitivity),float(radius))
    delta = strength*np.clip(smooth-gray,-sensitivity,sensitivity)
    result[selected] = np.clip(np.rint(image[selected].astype(np.float32)+
        delta[selected,None]),0,255).astype(np.uint8)
    return result


def correct_blur(image, *, strength=.5, radius=1.2, iterations=5, max_shift=25.0,
                 mask=None, protected_mask=None):
    """Early-stopped Landweber deconvolution for an assumed Gaussian PSF.

    Estimate luma only; limit the RGB correction to reduce ringing and
    amplification of noise. Cannot recover information absent from the image.
    """
    import cv2
    import numpy as np
    selected = _selection(image, mask, protected_mask)
    _bounded(strength,0,1)
    _bounded(radius,.3,3)
    _bounded(max_shift,1,60)
    if type(iterations) is not int or not 1 <= iterations <= 12:
        raise ValueError("Invalid iteration count")
    result = image.copy()
    if strength == 0 or not selected.any():
        return result
    gray = cv2.cvtColor(image,cv2.COLOR_RGB2GRAY).astype(np.float32)
    estimate = gray.copy()
    def blur(values):
        return cv2.GaussianBlur(values,(0,0),sigmaX=radius,
                                borderType=cv2.BORDER_REFLECT)
    for _ in range(iterations):
        residual = gray-blur(estimate)
        estimate = np.clip(estimate+blur(residual),0,255)
    delta = strength*np.clip(estimate-gray,-max_shift,max_shift)
    result[selected] = np.clip(np.rint(image[selected].astype(np.float32)+
        delta[selected,None]),0,255).astype(np.uint8)
    return result


def convert_monochrome(image, *, strength=1.0, red=30, green=59, blue=11,
                       mask=None, protected_mask=None):
    """Weighted RGB monochrome conversion, with normalized channel weights."""
    import numpy as np
    selected = _selection(image, mask, protected_mask)
    _bounded(strength,0,1)
    weights = (red,green,blue)
    if any(type(v) is not int or not 0 <= v <= 100 for v in weights) or sum(weights)==0:
        raise ValueError("At least one monochrome weight must be positive")
    result = image.copy()
    if strength == 0 or not selected.any():
        return result
    source = image[selected].astype(np.float32)
    normalized = np.array(weights,dtype=np.float32)/sum(weights)
    gray = source @ normalized
    result[selected] = np.clip(np.rint(source+strength*(gray[:,None]-source)),0,255).astype(np.uint8)
    return result
