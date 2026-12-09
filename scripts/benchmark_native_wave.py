"""Run from repository root after installing ArchivIA editable."""
import statistics
import time
import numpy as np
from archivia.native_bridge import wave,native_available
from archivia.restoration_band_correct_local import _axis_weights

def main():
    if not native_available():
        raise SystemExit("Native extension not installed; benchmark requires both engines.")
    rng = np.random.default_rng(42)
    for h,w in ((128,512),(128,2048),(512,2048)):
        iy,wy = _axis_weights(0,h,0,h)
        ix,wx = _axis_weights(0,w,0,w)
        args = (rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)),
                iy,ix,wy,wx,np.exp(2j*np.pi*np.arange(h)/23.45))
        ref = wave(*args,backend="numpy")
        actual = wave(*args,backend="native")
        np.testing.assert_allclose(ref,actual,rtol=1e-12,atol=1e-12)
        samples = {"numpy":[],"native":[]}
        for _ in range(3):
            for engine in samples:
                wave(*args,backend=engine)
        for i in range(21):
            for engine in (("numpy","native") if i%2==0 else ("native","numpy")):
                start = time.perf_counter()
                wave(*args,backend=engine)
                samples[engine].append(time.perf_counter()-start)
        a,b = (statistics.median(samples[k])*1000 for k in ("numpy","native"))
        print(f"{h}x{w}: NumPy {a:.3f} ms | C++ {b:.3f} ms | speedup {a/b:.2f}x | max error {np.max(np.abs(ref-actual)):.3g}")

if __name__ == "__main__":
    main()
