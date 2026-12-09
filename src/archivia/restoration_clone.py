"""Clone brush using a fixed source snapshot and local patch blending."""
import math


class CloneStroke:
    def __init__(self, image, source_point, start, *, width=20, opacity=1.0,
                 hardness=.75, protected_mask=None):
        import numpy as np
        if (not isinstance(image,np.ndarray) or image.dtype != np.uint8 or
                image.ndim != 3 or image.shape[2] not in (3,4) or not all(image.shape[:2])):
            raise ValueError("Expected uint8 RGB or RGBA image")
        if type(width) is not int or not 1 <= width <= 99:
            raise ValueError("Invalid brush width")
        if not all(math.isfinite(v) and 0 <= v <= 1 for v in (opacity,hardness)):
            raise ValueError("Invalid opacity or hardness")
        self.h,self.w = image.shape[:2]
        def point(value):
            x,y = value
            if not (math.isfinite(x) and math.isfinite(y) and 0 <= x < self.w and 0 <= y < self.h):
                raise ValueError("Point outside image")
            return int(x),int(y)
        sx,sy = point(source_point)
        dx,dy = point(start)
        self.offset = (sx-dx,sy-dy)
        if protected_mask is not None and (not isinstance(protected_mask,np.ndarray)
                or protected_mask.dtype != np.bool_ or protected_mask.shape != (self.h,self.w)):
            raise ValueError("Invalid protection mask")
        self.protection = protected_mask
        self.base = image.copy()
        self.result = image.copy()
        self.weights = np.zeros((self.h,self.w),dtype=np.float32)
        self.width = width
        self.opacity = opacity
        self.last = None
        coords = np.arange(width,dtype=np.float32)+.5-width/2
        distance = np.hypot(coords[:,None],coords[None,:])/(width/2)
        if hardness == 1:
            self.kernel = (distance <= 1).astype(np.float32)*opacity
        else:
            self.kernel = np.clip((1-distance)/(1-hardness),0,1)*opacity
        self.add_point(start)

    def _stamp(self,x,y):
        import numpy as np
        ox,oy = self.offset
        left,top = int(x)-self.width//2,int(y)-self.width//2
        x0,x1 = max(0,left,-ox),min(self.w,left+self.width,self.w-ox)
        y0,y1 = max(0,top,-oy),min(self.h,top+self.width,self.h-oy)
        if x1<=x0 or y1<=y0:
            return
        target = self.base[y0:y1,x0:x1]
        source = self.base[y0+oy:y1+oy,x0+ox:x1+ox]
        alpha = self.kernel[y0-top:y1-top,x0-left:x1-left].copy()
        if self.protection is not None:
            alpha[self.protection[y0:y1,x0:x1]] = 0
        if self.base.shape[2] == 4:
            alpha[(target[:,:,3]==0)|(source[:,:,3]==0)] = 0
        previous = self.weights[y0:y1,x0:x1]
        np.maximum(previous,alpha,out=previous)
        mixed = target[:,:,:3].astype(np.float32)+previous[:,:,None]*(
            source[:,:,:3].astype(np.float32)-target[:,:,:3])
        self.result[y0:y1,x0:x1,:3] = np.clip(np.rint(mixed),0,255).astype(np.uint8)

    def add_point(self,point):
        x,y = point
        if not (math.isfinite(x) and math.isfinite(y) and 0<=x<self.w and 0<=y<self.h):
            self.last = None
            return
        x,y = int(x),int(y)
        if self.last is None:
            self._stamp(x,y)
        else:
            x0,y0 = self.last
            steps = max(1,math.ceil(max(abs(x-x0),abs(y-y0))/max(1,self.width/5)))
            for i in range(1,steps+1):
                self._stamp(x0+(x-x0)*i/steps,y0+(y-y0)*i/steps)
        self.last = (x,y)

    def break_segment(self):
        self.last = None


def clone_stroke(image, *, source_point, points, width=20, opacity=1.0,
                 hardness=.75, protected_mask=None):
    points = iter(points)
    try:
        first = next(points)
    except StopIteration:
        raise ValueError("Empty stroke") from None
    stroke = CloneStroke(image,source_point,first,width=width,opacity=opacity,
                         hardness=hardness,protected_mask=protected_mask)
    for point in points:
        stroke.add_point(point)
    return stroke.result
