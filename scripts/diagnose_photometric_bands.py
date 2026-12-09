"""Local diagnostic CLI; never writes an image or uploads data."""
import argparse
import json
import numpy as np
from PIL import Image
from archivia.restoration_band_photometric import diagnose_photometric_bands


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--image",required=True)
    parser.add_argument("--period",required=True,type=float)
    parser.add_argument("--columns",type=int,default=4)
    parser.add_argument("--max-rows",type=int,default=4)
    parser.add_argument("--json",action="store_true",help="Print full report to stdout")
    args = parser.parse_args()
    with Image.open(args.image) as source:
        from archivia.restoration_band_diagnostics import MAX_PIXELS
        if source.width*source.height>MAX_PIXELS:
            parser.error("Image exceeds diagnostic pixel limit")
        image = np.array(source.convert("RGBA"))
    report = diagnose_photometric_bands(image,period=args.period,
        columns=args.columns,max_rows=args.max_rows)
    if args.json:
        print(json.dumps(report,indent=2,allow_nan=False))
        return
    print(f"Status: {report['status']} | period={report['period']} | grid={report['rows']}x{report['columns']}")
    print(f"Supported cells: {report['supported_cells']} | models: {report['model_counts']}")
    for cell in report["cells"]:
        errors = " | ".join(f"{k}={v:.3f}" for k,v in cell.get("validation_rms",{}).items())
        tones = " | ".join(f"tone {t['band']}: level={t['level']:.1f}, amplitude={t['amplitude']:.2f}, phase={t['phase_rad']:.2f}"
                           for t in cell.get("tone_evidence",[]))
        print(f"Cell {cell['row']},{cell['column']} {cell['bounds']} | {cell['status']} | model={cell['model']} | {errors}")
        if tones:
            print("  "+tones)


if __name__=="__main__":
    main()
