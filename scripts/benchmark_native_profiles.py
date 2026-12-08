"""Local profile extraction benchmark; no image modifications or uploads."""
import argparse
import statistics
import time
import numpy as np
from PIL import Image
from archivia import native_bridge as bridge


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--image", required=True)
    parser.add_argument("--runs", type=int, default=21)
    parser.add_argument("--masked", action="store_true",
                        help="Exclude a reproducible 8 percent of samples")
    args = parser.parse_args()
    if args.runs < 2:
        parser.error("At least two runs required")
    if not bridge.profiles_available() or getattr(bridge._native,"profiles_api_version",0)<2:
        parser.error("Rebuild and install native profiles API v2")
    with Image.open(args.image) as source:
        image = np.array(source.convert("RGBA"))
    print(f"Image: {image.shape} | runs={args.runs} | masked={args.masked} | NumPy={np.__version__}")
    rng = np.random.default_rng(42)
    dimensions = list(dict.fromkeys((min(h,image.shape[0]),min(w,image.shape[1]))
                      for h,w in ((160,48),(320,96),(640,192),image.shape[:2])))
    strategies = ("numpy","sequential","pairwise","float64")
    for h,w in dimensions:
        if h<2 or w<1:
            continue
        block = image[:h,:w].copy()
        mask = rng.random((h,w))<.08 if args.masked else np.zeros((h,w),dtype=bool)
        def run(strategy):
            return bridge.extract_profiles(block,mask,backend="numpy" if strategy=="numpy" else "native",
                       accumulation="sequential" if strategy=="numpy" else strategy)
        results = {s:run(s) for s in strategies}
        reference = results["numpy"]
        print(f"\n{h}x{w}")
        if reference is None:
            if any(v is not None for v in results.values()):
                raise SystemExit("Context classification mismatch")
            print("Insufficient context for all strategies")
            continue
        for s in strategies:
            if results[s] is None or results[s].keys()!=reference.keys():
                raise SystemExit(f"Profile structure mismatch: {s}")
        samples = {s:[] for s in strategies}
        for i in range(args.runs):
            offset = i % len(strategies)
            for s in strategies[offset:]+strategies[:offset]:
                start = time.perf_counter_ns()
                run(s)
                samples[s].append(time.perf_counter_ns()-start)
        baseline = statistics.median(samples["numpy"])
        for s in strategies:
            delta = {k:np.abs(reference[k]-results[s][k]) for k in reference}
            maximum = max(float(d.max()) for d in delta.values())
            rms = float(np.sqrt(np.mean(np.concatenate(list(delta.values()))**2)))
            elapsed = statistics.median(samples[s])
            channel_errors = " ".join(f"{k}={d.max():.3e}" for k,d in delta.items())
            print(f"  {s:10s} {elapsed/1e6:9.3f} ms | speedup {baseline/elapsed:.2f}x | "
                  f"max {maximum:.3e} | RMS {rms:.3e} | "
                  f"{'PASS' if maximum<=1e-4 else 'ABOVE TOLERANCE'} | {channel_errors}")


if __name__ == "__main__":
    main()
