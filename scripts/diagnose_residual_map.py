"""Compare the existing full-profile correction with its source, locally."""
import argparse
import json
import numpy as np
from PIL import Image
from archivia.restoration_band_diagnostics import MAX_PIXELS
from archivia.restoration_band_correct_profile import preview_periodic_profile_correction
from archivia.restoration_band_residual_map import compare_periodic_residuals


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--image",required=True)
    parser.add_argument("--period",required=True,type=float)
    parser.add_argument("--max-shift",type=int,default=8)
    parser.add_argument("--json",action="store_true")
    args=parser.parse_args()
    with Image.open(args.image) as source:
        if source.width*source.height>MAX_PIXELS:
            parser.error("Image exceeds pixel limit")
        image=np.array(source.convert("RGBA"))
    orders=[k for k in (1,2,3) if k<args.period/2]
    corrected,correction=preview_periodic_profile_correction(
        image,period=args.period,modeled_orders=(1,),mode="full",
        strength_percent=100,max_shift=args.max_shift)
    if correction["status"]!="preview_ready":
        print("Correction:",correction["status"])
        return
    report=compare_periodic_residuals(image,corrected,period=args.period,orders=orders)
    if args.json:
        print(json.dumps(dict(correction=correction,residual_map=report),allow_nan=False,indent=2))
        return
    print(f"Correction: {correction['status']} | changed pixels={correction['changed_pixels']}")
    print(f"Grid: {report['rows']}x{report['columns']} | measured={report['measured_cells']} | supported residuals={len(report['hotspots'])}")
    print("Luminance RMS after correction (levels; -- = unavailable):")
    cells={(c["row"],c["column"]):c["channels"].get("luma") for c in report["cells"]}
    for i in range(report["rows"]):
        print(" ".join(f"{cells[i,j]['after_rms']:6.2f}" if cells.get((i,j)) else "    --" for j in range(report["columns"])))
    for spot in report["hotspots"][:8]:
        print(f"Hotspot {spot['row']},{spot['column']} bounds={spot['bounds']} RMS {spot['before_rms']:.3f} -> {spot['after_rms']:.3f}")
        for harmonic in cells[spot["row"],spot["column"]]["harmonics"]:
            print(f"  H{harmonic['order']}: {harmonic['before_amplitude']:.3f} -> {harmonic['after_amplitude']:.3f}")


if __name__=="__main__":
    main()
