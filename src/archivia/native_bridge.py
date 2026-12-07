"""Experimental native wave kernel; no mandatory compiled dependency."""
try:
    from . import _archivia_native as _native
except ImportError:
    _native = None

def native_available():
    return _native is not None and getattr(_native,"api_version",None)==1

def wave(nodes,iy,ix,wy,wx,phase,*,backend="auto"):
    """Inputs must not be mutated concurrently during native computation."""
    import numpy as np
    from .restoration_band_correct_local import _wave
    if backend not in ("auto","numpy","native"):
        raise ValueError("Invalid backend")
    if backend=="numpy" or (backend=="auto" and not native_available()):
        return _wave(nodes,iy,ix,wy,wx,phase)
    if not native_available():
        raise RuntimeError("Native engine unavailable")
    args = tuple(np.ascontiguousarray(v,dtype=d) for v,d in zip(
        (nodes,iy,ix,wy,wx,phase),
        (np.complex128,np.int64,np.int64,np.float64,np.float64,np.complex128)))
    return _native.wave(*args)
