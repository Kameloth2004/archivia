"""Full regional restoration benchmark, excluding file decoding and GUI."""
import argparse
import statistics
import time
import numpy as np
from archivia import native_bridge
from archivia.native_bridge import native_available
from unittest.mock import patch
from archivia.restoration_band_correct_local import preview_local_band_correction
from archivia.restoration_band_correct_profile import preview_periodic_profile_correction

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--image",help="Optional local image; no uploads")
    parser.add_argument("--period",type=float,default=24.)
    parser.add_argument("--runs",type=int,default=5)
    parser.add_argument("--compare-wave-batch",action="store_true",
                        help="Compare full restoration against legacy single-wave C++")
    args = parser.parse_args()
    if args.runs<2:
        parser.error("At least two runs required")
    if not native_available():
        raise SystemExit("Native engine unavailable")
    if args.compare_wave_batch and not native_bridge.wave_batch_available():
        raise SystemExit("Wave Batch unavailable; rebuild extension")
    if args.image:
        from PIL import Image
        with Image.open(args.image) as f:
            image = np.array(f.convert("RGBA" if "A" in f.getbands() else "RGB"))
    else:
        y,x = np.arange(1024)[:,None],np.arange(1024)[None,:]
        phase = 2*np.pi*y/args.period
        base = 100+.015*y+.02*x+8*np.sin(phase)+5*np.cos(3*phase)
        image = np.rint(np.stack((base+3*np.sin(phase),base,base-2),axis=2)).astype(np.uint8)
    cases = [
        ("residual",preview_local_band_correction,dict(refine_persistent=True)),
        ("profile_full",preview_periodic_profile_correction,dict(mode="full")),
        ("profile_remaining",preview_periodic_profile_correction,dict(mode="remaining"))]
    print(f"Image: {image.shape} | period={args.period} | runs={args.runs}")
    for label,fn,opts in cases:
        kw = dict(period=args.period,strength_percent=100,**opts)
        a,ra = fn(image,backend="numpy",**kw)
        b,rb = fn(image,backend="native",**kw)
        delta = np.abs(a.astype(np.int16)-b.astype(np.int16))
        equal = np.array_equal(a,b)
        reports_equal = {k:v for k,v in ra.items() if k!="backend"}=={k:v for k,v in rb.items() if k!="backend"}
        print(f"{label}: statuses {ra['status']}/{rb['status']} | equal pixels={equal} | max delta={delta.max()} | equal reports={reports_equal}")
        if not equal or not reports_equal:
            raise SystemExit("Backend parity failure; investigate before comparing performance")
        if ra["status"]!="preview_ready" or not ra["changed_pixels"]:
            print("No effective preview; skipping timing")
            continue
        if args.compare_wave_batch:
            with patch.object(native_bridge,"wave_batch_available",new=lambda: False):
                old,old_report = fn(image,backend="native",**kw)
            exact = np.array_equal(old,b) and old_report==rb
            print(f"  Legacy C++ vs Wave Batch: equal pixels and reports={exact}")
            if not exact:
                raise SystemExit("Legacy native parity failure")
            times = {"legacy":[],"batch":[]}
            for i in range(args.runs):
                for engine in (("legacy","batch") if i%2==0 else ("batch","legacy")):
                    if engine=="legacy":
                        with patch.object(native_bridge,"wave_batch_available",new=lambda: False):
                            start = time.perf_counter()
                            fn(image,backend="native",**kw)
                            elapsed = time.perf_counter()-start
                    else:
                        start = time.perf_counter()
                        fn(image,backend="native",**kw)
                        elapsed = time.perf_counter()-start
                    times[engine].append(elapsed)
            old_time,new_time = (statistics.median(times[k]) for k in times)
            print(f"  Legacy C++ {old_time:.4f} s | Wave Batch {new_time:.4f} s | speedup {old_time/new_time:.2f}x")
        samples = {"numpy":[],"native":[]}
        for i in range(args.runs):
            for engine in (("numpy","native") if i%2==0 else ("native","numpy")):
                start = time.perf_counter()
                fn(image,backend=engine,**kw)
                samples[engine].append(time.perf_counter()-start)
        t1,t2 = (statistics.median(samples[k]) for k in ("numpy","native"))
        print(f"  NumPy {t1:.4f} s | C++ {t2:.4f} s | speedup {t1/t2:.2f}x")

if __name__ == "__main__":
    main()
