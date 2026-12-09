"""Experimental native wave kernel; no mandatory compiled dependency."""
try:
    from . import _archivia_native as _native
except ImportError:
    _native = None

def native_available():
    return _native is not None and getattr(_native,"api_version",None)==1

def resolve_backend(backend="auto"):
    if backend not in ("auto","numpy","native"):
        raise ValueError("Invalid backend")
    if backend=="auto":
        return "native" if native_available() else "numpy"
    if backend=="native" and not native_available():
        raise RuntimeError("Native engine unavailable")
    return backend

def wave(nodes,iy,ix,wy,wx,phase,*,backend="auto"):
    """Inputs must not be mutated concurrently during native computation."""
    import numpy as np
    from .restoration_band_correct_local import _wave
    if resolve_backend(backend)=="numpy":
        return _wave(nodes,iy,ix,wy,wx,phase)
    args = tuple(np.ascontiguousarray(v,dtype=d) for v,d in zip(
        (nodes,iy,ix,wy,wx,phase),
        (np.complex128,np.int64,np.int64,np.float64,np.float64,np.complex128)))
    return _native.wave(*args)


def profiles_available():
    """Separate capability: old wave-only binaries remain compatible."""
    return native_available() and getattr(_native,"profiles_api_version",None) in (1,2)

def extract_profiles(block, excluded=None, *, backend="numpy", accumulation="sequential"):
    """Experimental extraction; NumPy remains the default until validated."""
    import numpy as np
    from .restoration_band_local import _profiles
    if backend not in ("auto","numpy","native"):
        raise ValueError("Invalid backend")
    if accumulation not in ("sequential","pairwise","float64"):
        raise ValueError("Invalid accumulation strategy")
    if not isinstance(block,np.ndarray) or block.dtype!=np.uint8 or (
            block.ndim!=2 and (block.ndim!=3 or block.shape[2] not in (3,4))):
        raise ValueError("Expected uint8 grayscale, RGB or RGBA")
    h,w = block.shape[:2]
    if h<2 or w<1:
        raise ValueError("Invalid profile shape")
    if excluded is not None and (not isinstance(excluded,np.ndarray)
            or excluded.dtype!=np.bool_ or excluded.shape!=(h,w)):
        raise ValueError("Expected boolean exclusion mask")
    if backend=="numpy" or (backend=="auto" and not profiles_available()):
        return _profiles(block,excluded)
    if not profiles_available():
        raise RuntimeError("Native profile extraction unavailable; rebuild extension")
    mask = np.zeros((h,w),dtype=bool) if excluded is None else np.ascontiguousarray(excluded)
    if getattr(_native,"profiles_api_version",None)==1:
        if accumulation!="sequential":
            raise RuntimeError("Rebuild extension for accumulation strategies")
        result = _native.extract_profiles(np.ascontiguousarray(block),mask)
    else:
        result = _native.extract_profiles(np.ascontiguousarray(block),mask,accumulation)
    if result is None:
        return None
    names = ("luma",) if block.ndim==2 else ("luma","red_green","blue_green")
    return dict(zip(names,result))


def pairwise_profiles_available():
    """Only the validated reduction strategy is eligible for integration."""
    return profiles_available() and getattr(_native,"profiles_api_version",None)==2


def restoration_profiles(block, excluded=None, *, backend="auto"):
    """Dispatch regional sampling, preserving compatibility with wave-only builds."""
    resolved = resolve_backend(backend)
    if resolved=="native" and pairwise_profiles_available():
        return extract_profiles(block,excluded,backend="native",accumulation="pairwise")
    from .restoration_band_local import _profiles
    return _profiles(block,excluded)


def coefficient_nodes_available():
    """Independent capability; previous native binaries remain usable."""
    return native_available() and getattr(_native,"coefficient_nodes_api_version",None)==1


def coefficient_nodes(values, active, *, backend="numpy"):
    """Explicit coefficient generation backend for benchmarks and restoration."""
    import numpy as np
    from .restoration_band_correct_local import _coefficient_nodes
    if backend not in ("auto","numpy","native"):
        raise ValueError("Invalid backend")
    if (not isinstance(values,np.ndarray) or values.dtype!=np.complex128
            or values.ndim!=2 or not all(1<=n<=1024 for n in values.shape)
            or not isinstance(active,np.ndarray) or active.dtype!=np.bool_
            or active.shape!=values.shape):
        raise ValueError("Expected complex128 grid and matching boolean mask")
    if backend=="numpy" or (backend=="auto" and not coefficient_nodes_available()):
        return _coefficient_nodes(values,active)
    if not coefficient_nodes_available():
        raise RuntimeError("Native coefficient nodes unavailable; rebuild extension")
    return _native.coefficient_nodes(np.ascontiguousarray(values),np.ascontiguousarray(active))


def restoration_coefficient_nodes(values, active, *, backend="auto"):
    """Use the native kernel when present, including with older wave-only builds."""
    resolved = resolve_backend(backend)
    if resolved=="native" and coefficient_nodes_available():
        return coefficient_nodes(values,active,backend="native")
    from .restoration_band_correct_local import _coefficient_nodes
    return _coefficient_nodes(values,active)


def wave_batch_available():
    return native_available() and getattr(_native,"wave_batch_api_version",None)==1


def wave_batch(nodes, iy, ix, wy, wx, phases, *, backend="numpy"):
    """Experimental sum of harmonic fields, with sequential accumulation.

    The native_single backend is the existing C++ wave reference.
    Inputs must not be mutated concurrently.
    """
    import numpy as np
    if backend not in ("auto","numpy","native","native_single"):
        raise ValueError("Invalid wave batch backend")
    n,y,x,a,b,p = (np.ascontiguousarray(v,dtype=d) for v,d in zip(
        (nodes,iy,ix,wy,wx,phases),
        (np.complex128,np.int64,np.int64,np.float64,np.float64,np.complex128)))
    if (n.ndim!=3 or n.shape[1:]!=(3,3) or n.shape[0]>256
            or any(v.ndim!=1 for v in (y,x,a,b))
            or y.size!=a.size or x.size!=b.size
            or p.shape!=(n.shape[0],y.size) or max(y.size,x.size)>4096):
        raise ValueError("Invalid wave batch shapes")
    if (np.any((y<0)|(y>1)) or np.any((x<0)|(x>1))
            or not np.all(np.isfinite(a)&(a>=0)&(a<=1))
            or not np.all(np.isfinite(b)&(b>=0)&(b<=1))):
        raise ValueError("Invalid wave batch weights")
    if backend=="native" or (backend=="auto" and wave_batch_available()):
        if not wave_batch_available():
            raise RuntimeError("Native wave batch unavailable; rebuild extension")
        return _native.wave_batch(n,y,x,a,b,p)
    engine = "native" if backend=="native_single" else "numpy"
    if engine=="native" and not native_available():
        raise RuntimeError("Native engine unavailable")
    result = np.zeros((y.size,x.size),dtype=np.float64)
    for patch,phase in zip(n,p):
        result += wave(patch,y,x,a,b,phase,backend=engine)
    return result


def restoration_wave_field(nodes, iy, ix, wy, wx, phases, *, backend="auto"):
    """Accumulate one channel, retaining the original order and old binaries.

    Production tiles supply matching sequences of active patches and phases.
    Oversized batches use the original single-wave path, without regrouping.
    """
    import numpy as np
    resolved = resolve_backend(backend)
    if len(nodes)!=len(phases):
        raise ValueError("Mismatched harmonic sequences")
    if resolved=="native" and wave_batch_available() and 0<len(nodes)<=256:
        # The C++ boundary validates shapes, indices and weights. Avoid
        # repeating the experimental benchmark wrapper's Python validation.
        args = tuple(np.ascontiguousarray(v,dtype=d) for v,d in zip(
            (nodes,iy,ix,wy,wx,phases),
            (np.complex128,np.int64,np.int64,np.float64,np.float64,np.complex128)))
        return _native.wave_batch(*args)
    result = np.zeros((len(iy),len(ix)),dtype=np.float64)
    for patch,phase in zip(nodes,phases):
        result += wave(patch,iy,ix,wy,wx,phase,backend=resolved)
    return result
