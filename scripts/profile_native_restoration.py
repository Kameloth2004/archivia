"""Profile complete restoration calls; no image writes or uploads."""
import argparse
import platform
from pathlib import Path
import numpy as np
from archivia.performance_profiler import PerformanceProfiler, write_profile_json
from archivia.native_bridge import native_available
from archivia.restoration_band_correct_local import preview_local_band_correction
from archivia.restoration_band_correct_profile import preview_periodic_profile_correction


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--image", type=Path)
    parser.add_argument("--period", type=float, default=24.)
    parser.add_argument("--backend", choices=("both","numpy","native"), default="both")
    parser.add_argument("--method", choices=("all","residual","profile_full","profile_remaining"), default="all")
    parser.add_argument("--modeled-orders", type=int, nargs="+", default=[1])
    parser.add_argument("--strength", type=int, default=100)
    parser.add_argument("--top", type=int, default=15)
    parser.add_argument("--json", type=Path)
    args = parser.parse_args()
    if args.top < 1 or not 0 <= args.strength <= 100 or not np.isfinite(args.period) or args.period <= 0:
        parser.error("Invalid top, strength or period")
    if args.backend != "numpy" and not native_available():
        parser.error("Native extension unavailable; use --backend numpy or install it")
    if args.json and args.json.exists():
        parser.error("JSON destination already exists; choose another path")
    if args.image:
        from PIL import Image
        with Image.open(args.image) as f:
            image = np.array(f.convert("RGBA" if "A" in f.getbands() or "transparency" in f.info else "RGB"))
    else:
        y,x = np.arange(1024)[:,None],np.arange(1024)[None,:]
        phase = 2*np.pi*y/args.period
        base = 100+.015*y+.02*x+8*np.sin(phase)+5*np.cos(3*phase)
        image = np.rint(np.stack((base+3*np.sin(phase),base,base-2),axis=2)).astype(np.uint8)
    cases = [
        ("residual",preview_local_band_correction,dict(refine_persistent=True)),
        ("profile_full",preview_periodic_profile_correction,dict(mode="full",modeled_orders=tuple(args.modeled_orders))),
        ("profile_remaining",preview_periodic_profile_correction,dict(mode="remaining",modeled_orders=tuple(args.modeled_orders)))]
    engines = ("numpy","native") if args.backend=="both" else (args.backend,)
    output = dict(schema_version=1, python=platform.python_version(), platform=platform.system(),
                  numpy=np.__version__, image_shape=list(image.shape), period=args.period,
                  strength=args.strength, modeled_orders=args.modeled_orders, runs=[])
    for label,fn,opts in cases:
        if args.method not in ("all",label):
            continue
        reference = None
        for engine in engines:
            kw = dict(period=args.period,strength_percent=args.strength,backend=engine,**opts)
            fn(image,**kw)  # warm-up outside profile
            profiler = PerformanceProfiler()
            def operation():
                with profiler.stage("restoration_total"):
                    return fn(image,**kw)
            (pixels,report),profile = profiler.run(operation)
            parity = None
            if reference is None:
                reference = (pixels, {k:v for k,v in report.items() if k!="backend"})
            else:
                parity = bool(np.array_equal(reference[0],pixels) and
                              reference[1]=={k:v for k,v in report.items() if k!="backend"})
            print(f"\n{label} / {engine} | {report['status']} | profiled {profile['elapsed_ns']/1e9:.4f} s | parity={parity}")
            print(f"{'OWN ms':>10} {'CUM ms':>10} {'CALLS':>10} {'OWN %':>8}  FUNCTION")
            for row in profile["functions"][:args.top]:
                print(f"{row['own_seconds']*1000:10.3f} {row['cumulative_seconds']*1000:10.3f} {row['calls']:10d} {row['own_percent']:8.2f}  {row['file']}:{row['line']} {row['function']}")
            output["runs"].append(dict(method=label,backend=engine,status=report["status"],
                                       changed_pixels=report["changed_pixels"],parity=parity,profile=profile))
    if args.json:
        write_profile_json(args.json,output)
        print(f"\nJSON: {args.json}")
    if any(r["parity"] is False for r in output["runs"]):
        raise SystemExit("Backend parity failed")


if __name__ == "__main__":
    main()
