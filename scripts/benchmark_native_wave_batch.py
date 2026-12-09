"""Compare batched C++ against the already integrated single-wave C++."""
import statistics
import time
import numpy as np
from archivia.native_bridge import wave_batch,wave_batch_available
from archivia.restoration_band_correct_local import _axis_weights

def main():
    if not wave_batch_available():
        raise SystemExit("Rebuild and install native extension first.")
    rng = np.random.default_rng(42)
    for h,w in ((64,95),(128,95),(128,512)):
        iy,wy = _axis_weights(0,h,0,h)
        ix,wx = _axis_weights(0,w,0,w)
        for count in (1,2,5,11,20):
            nodes = rng.normal(size=(count,3,3))+1j*rng.normal(size=(count,3,3))
            phases = np.exp(2j*np.pi*np.arange(1,count+1)[:,None]*np.arange(h)[None,:]/23.45)
            args = nodes,iy,ix,wy,wx,phases
            ref = wave_batch(*args,backend="native_single")
            actual = wave_batch(*args,backend="native")
            np.testing.assert_array_equal(ref,actual)
            np.testing.assert_allclose(actual,wave_batch(*args,backend="numpy"),rtol=1e-12,atol=1e-12)
            samples = {"native_single":[],"native":[]}
            for _ in range(3):
                for engine in samples:
                    wave_batch(*args,backend=engine)
            for i in range(21):
                for engine in (("native_single","native") if i%2==0 else ("native","native_single")):
                    start = time.perf_counter()
                    wave_batch(*args,backend=engine)
                    samples[engine].append(time.perf_counter()-start)
            a,b = (statistics.median(samples[k])*1000 for k in samples)
            print(f"{h}x{w} | harmonics={count} | exact=True | single C++ {a:.3f} ms | batch C++ {b:.3f} ms | speedup {a/b:.2f}x")

if __name__ == "__main__":
    main()
