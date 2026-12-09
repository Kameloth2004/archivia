"""Compare coefficient node kernels with identical complex grids."""
import argparse
import statistics
import time
import numpy as np
from archivia import native_bridge as bridge


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs",type=int,default=21)
    parser.add_argument("--batch",type=int,default=33)
    args = parser.parse_args()
    if args.runs<2 or args.batch<1:
        parser.error("Invalid runs or batch")
    if not bridge.coefficient_nodes_available():
        parser.error("Rebuild and install the native coefficient kernel")
    rng = np.random.default_rng(314)
    for rows,cols in ((4,8),(8,8),(8,16)):
        for density in (1.,.75,.25):
            values = rng.normal(size=(rows,cols,args.batch))+1j*rng.normal(size=(rows,cols,args.batch))
            active = rng.random((rows,cols))<density
            inputs = [values[:,:,i] for i in range(args.batch)]
            def run(backend):
                return [bridge.coefficient_nodes(v,active,backend=backend) for v in inputs]
            a,b = run("numpy"),run("native")
            error = max(float(np.max(np.abs(x-y))) for x,y in zip(a,b))
            exact = all(np.array_equal(x,y) for x,y in zip(a,b))
            print(f"{rows}x{cols} | active={active.sum()}/{active.size} | batch={args.batch} | exact={exact} | max error={error:.3e}")
            if not exact:
                raise SystemExit("Coefficient parity failure")
            samples = {"numpy":[],"native":[]}
            for i in range(args.runs):
                for backend in (("numpy","native") if i%2==0 else ("native","numpy")):
                    start = time.perf_counter_ns()
                    run(backend)
                    samples[backend].append(time.perf_counter_ns()-start)
            t1,t2 = (statistics.median(samples[k]) for k in ("numpy","native"))
            print(f"  NumPy {t1/1e6:.3f} ms | C++ {t2/1e6:.3f} ms | speedup {t1/t2:.2f}x")


if __name__ == "__main__":
    main()
