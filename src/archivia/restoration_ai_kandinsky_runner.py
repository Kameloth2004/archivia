"""Command-line inference in the separately configured Kandinsky environment."""
import argparse
import os
import time
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model-dir", required=True)
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--device", choices=("auto","cuda","cpu"), default="auto")
    parser.add_argument("--creativity", type=int, choices=range(9), default=0)
    args = parser.parse_args()
    os.environ["HF_HUB_OFFLINE"] = "1"
    os.environ["TRANSFORMERS_OFFLINE"] = "1"
    os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"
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
    print("Loading model",flush=True)
    pipe = KandinskyImageSRPipeline.from_pretrained(str(folder), dtype=dtype,
                                                   local_files_only=True).to(device)
    print("Running inference",flush=True)
    with torch.inference_mode():
        output = pipe(image, upscale_factor=1, creativity=args.creativity).images[0]
    if output.size != image.size:
        raise ValueError("Unexpected output size")
    output.convert("RGB").save(args.output,format="PNG")
    print("Completed in %.2f seconds"%(time.monotonic()-started),flush=True)


if __name__ == "__main__":
    main()
