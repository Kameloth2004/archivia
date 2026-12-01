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
