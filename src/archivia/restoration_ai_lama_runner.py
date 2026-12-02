"""Run Big-LaMa in its separate local Python environment."""
import argparse
import hashlib
import json
import time
from pathlib import Path

MODEL_SHA256 = "344c77bbcb158f17dd143070d1e789f38a66c04202311ae3a258ef66667a9ea9"
MAX_PIXELS = 8_000_000


def verify_weights(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(1024*1024), b""):
            digest.update(block)
    if digest.hexdigest() != MODEL_SHA256:
        raise ValueError("Big-LaMa weights differ from the validated reference.")


def infer(model, image, mask, device):
    import numpy as np
    import torch
    if (image.ndim != 3 or image.shape[2] != 3 or image.dtype != np.uint8
            or mask.shape != image.shape[:2] or mask.dtype != np.bool_
            or not mask.any()):
        raise ValueError("Invalid RGB image or mask.")
    h,w = mask.shape
    pad_h,pad_w = (-h)%8,(-w)%8
    padded = np.pad(image, ((0,pad_h),(0,pad_w),(0,0)), mode="edge")
    padded_mask = np.pad(mask, ((0,pad_h),(0,pad_w)), mode="constant")
    img = torch.from_numpy(padded).permute(2,0,1).unsqueeze(0).to(device=device,dtype=torch.float32)/255
    msk = torch.from_numpy(padded_mask).unsqueeze(0).unsqueeze(0).to(device=device,dtype=torch.float32)
    with torch.inference_mode():
        output = model(img,msk)
    if tuple(output.shape) != tuple(img.shape):
        raise ValueError("Unexpected neural output dimensions.")
    if not torch.isfinite(output).all().item():
        raise ValueError("Nonfinite neural output.")
    rgb = output[0,:,:h,:w].permute(1,2,0).clamp(0,1).mul(255).round().to(torch.uint8).cpu().numpy()
    result = image.copy()
    result[mask] = rgb[mask]
    return result


def mark_stage(path, stage):
    if path:
        with Path(path).open("a", encoding="utf-8") as stream:
            stream.write(stage + "\n")


def main():
    parser = argparse.ArgumentParser()
    for name in ("model","input","mask","output","report"):
        parser.add_argument("--"+name, required=True)
    parser.add_argument("--device", choices=("auto","cuda","cpu"), default="auto")
    parser.add_argument("--stages")
    args = parser.parse_args()
    mark_stage(args.stages, "imports")
    import numpy as np
    import torch
    from PIL import Image
    with Image.open(args.input) as opened:
        w,h = opened.size
        if w*h > MAX_PIXELS:
            raise ValueError("Input exceeds 8 megapixels.")
        image = np.array(opened.convert("RGB"))
    with Image.open(args.mask) as opened:
        if opened.size != (w,h):
            raise ValueError("Mask dimensions differ from image.")
        raw = np.array(opened.convert("L"))
    if not np.all((raw==0)|(raw==255)) or not raw.any():
        raise ValueError("A nonempty binary mask is required.")
    mask = raw==255
    device = ("cuda" if torch.cuda.is_available() else "cpu") if args.device=="auto" else args.device
    if device=="cuda" and not torch.cuda.is_available():
        raise RuntimeError("CUDA unavailable.")
    mark_stage(args.stages, "load")
    verify_weights(args.model)
    start = time.monotonic()
    print("Loading Big-LaMa", flush=True)
    model = torch.jit.load(args.model,map_location=device).eval()
    if device=="cuda":
        torch.cuda.synchronize()
        torch.cuda.reset_peak_memory_stats()
    loaded = time.monotonic()
    mark_stage(args.stages, "infer")
    print("Running masked inference", flush=True)
    result = infer(model,image,mask,device)
    if device=="cuda":
        mark_stage(args.stages, "sync")
        torch.cuda.synchronize()
    inferred = time.monotonic()
    mark_stage(args.stages, "save")
    Image.fromarray(result).save(args.output,format="PNG")
    report = dict(schema=1,ok=True,model="lama",factor=1,width=w,height=h,
                  device=device,masked_pixels=int(mask.sum()),
                  load_seconds=round(loaded-start,3),
                  inference_seconds=round(inferred-loaded,3),
                  elapsed_seconds=round(time.monotonic()-start,3),
                  peak_vram_bytes=int(torch.cuda.max_memory_allocated()) if device=="cuda" else 0)
    Path(args.report).write_text(json.dumps(report),encoding="utf-8")
    print(json.dumps(report),flush=True)
    mark_stage(args.stages, "exit")


if __name__=="__main__":
    main()
