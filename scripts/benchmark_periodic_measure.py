"""Compare periodic measurement candidates on identical regional profiles."""
import argparse
import math
import statistics
import time
import numpy as np
from PIL import Image
from archivia.restoration_band_local import _profiles
from archivia.restoration_band_profile import _measure, _measure_vectorized


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--image", required=True)
    parser.add_argument("--period", type=float, default=23.45)
    parser.add_argument("--runs", type=int, default=7)
    parser.add_argument("--modeled-orders", type=int, nargs="+", default=[1,2])
    args = parser.parse_args()
    if args.runs<2 or not 3<=args.period<=128:
        parser.error("Invalid runs or period")
    if any(not 1<=k<args.period/2 for k in args.modeled_orders):
        parser.error("Invalid modeled orders")
    with Image.open(args.image) as source:
        image = np.array(source.convert("RGBA"))
    h,w = image.shape[:2]
    rows = min(8,h//(math.ceil(6*args.period)+2))
    if rows<1 or w<128:
        parser.error("Insufficient image dimensions")
    bins = max(16,2*math.ceil(args.period))
    ye,xe = np.linspace(0,h,rows+1,dtype=int),np.linspace(0,w,9,dtype=int)
    cases = []
    for i in range(rows):
        for j in range(8):
            y0,y1,x0,x1 = map(int,(ye[i],ye[i+1],xe[j],xe[j+1]))
            mid = (x0+x1)//2
            a,b = (_profiles(image[y0:y1,l:r],None) for l,r in ((x0,mid),(mid,x1)))
            if a is None or b is None:
                continue
            for name in a:
                cases.append((a[name],b[name],y0,args.period,bins,sorted(set(args.modeled_orders))))
    if not cases:
        raise SystemExit("No valid regional profiles")
    reference = [_measure(*c) for c in cases]
    candidate = [_measure_vectorized(*c) for c in cases]
    equal = sum(a==b for a,b in zip(reference,candidate))
    print(f"Image: {image.shape} | cases={len(cases)} | exact parity={equal}/{len(cases)}")
    if equal!=len(cases):
        for i,(a,b) in enumerate(zip(reference,candidate)):
            if a!=b:
                print(f"First mismatch: case {i}")
                if a is not None and b is not None:
                    print("Different fields:",[k for k in a if a[k]!=b[k]])
                break
        raise SystemExit("Exact parity failure; candidate remains isolated")
    samples = [[],[]]
    functions = (_measure,_measure_vectorized)
    for i in range(args.runs):
        for j in ((0,1) if i%2==0 else (1,0)):
            start = time.perf_counter()
            for c in cases:
                functions[j](*c)
            samples[j].append(time.perf_counter()-start)
    a,b = map(statistics.median,samples)
    print(f"Reference {a*1000:.3f} ms | Vectorized {b*1000:.3f} ms | speedup {a/b:.2f}x")


if __name__ == "__main__":
    main()
