"""Command-line inference in the separately configured Kandinsky environment."""
import argparse
import json
import os
import time
from pathlib import Path


def mark_stage(path, stage):
    if path:
        with Path(path).open("a", encoding="utf-8") as stream:
            stream.write(stage + "\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model-dir", required=True)
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--report", help="JSON de execução concluída")
    parser.add_argument("--stages", help="Registro temporário das etapas")
    parser.add_argument("--device", choices=("auto","cuda","cpu"), default="auto")
    parser.add_argument("--creativity", type=int, choices=range(9), default=0)
    args = parser.parse_args()
    os.environ["HF_HUB_OFFLINE"] = "1"
    os.environ["TRANSFORMERS_OFFLINE"] = "1"
    os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"
    mark_stage(args.stages, "imports")
    import torch
    from PIL import Image
    from kandinsky_image_sr import KandinskyImageSRPipeline
    folder = Path(args.model_dir)
    if not folder.is_absolute() or not folder.is_dir():
        raise ValueError("Local model directory required")
    device = ("cuda" if torch.cuda.is_available() else "cpu") if args.device=="auto" else args.device
    if device=="cuda" and not torch.cuda.is_available():
        raise RuntimeError("CUDA unavailable")
    if device=="cuda" and not torch.cuda.is_bf16_supported():
        raise RuntimeError("BF16 unavailable")
    dtype = torch.bfloat16 if device=="cuda" else torch.float32
    with Image.open(args.input) as opened:
        if opened.width*opened.height > 8_000_000:
            raise ValueError("Input exceeds pixel limit")
        image = opened.convert("RGB")
    started = time.monotonic()
    mark_stage(args.stages, "load")
    print("Loading model",flush=True)
    pipe = KandinskyImageSRPipeline.from_pretrained(str(folder), dtype=dtype,
                                                   local_files_only=True).to(device)
    loaded = time.monotonic()
    mark_stage(args.stages, "infer")
    print("Running inference",flush=True)
    with torch.inference_mode():
        output = pipe(image, upscale_factor=1, creativity=args.creativity).images[0]
    if device == "cuda":
        mark_stage(args.stages, "sync")
        torch.cuda.synchronize()
    inferred = time.monotonic()
    if output.size != image.size:
        raise ValueError("Unexpected output size")
    mark_stage(args.stages, "save")
    output.convert("RGB").save(args.output,format="PNG")
    report = {"schema": 1, "ok": True, "model": "kandinsky-imagesr",
              "factor": 1, "device": device, "creativity": args.creativity,
              "width": output.width, "height": output.height,
              "load_seconds": round(loaded-started, 3),
              "inference_seconds": round(inferred-loaded, 3),
              "elapsed_seconds": round(time.monotonic()-started, 3)}
    if args.report:
        Path(args.report).write_text(json.dumps(report), encoding="utf-8")
    print(json.dumps(report), flush=True)
    mark_stage(args.stages, "exit")


if __name__ == "__main__":
    main()
