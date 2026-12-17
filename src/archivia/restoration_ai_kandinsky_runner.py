"""Command-line inference in the separately configured Kandinsky environment."""
import argparse
import json
import inspect
import os
import time
from pathlib import Path


def mark_stage(path, stage):
    if path:
        with Path(path).open("a", encoding="utf-8") as stream:
            stream.write(stage + "\n")


def pipeline_options(pipe, factor, creativity, overlap, tile_batch_size):
    """Validate the actual pipeline and its baked-weight restrictions."""
    if factor not in pipe.config.upscale_factors:
        raise ValueError("Factor not supported by this local bundle")
    if tile_batch_size != 1 and getattr(pipe.transformer.config, "baked_visual_modulation", False):
        raise ValueError("This baked bundle requires one tile per call")
    options = {"upscale_factor": factor, "creativity": creativity}
    available = inspect.signature(pipe.__call__).parameters
    for key, value in (("overlap", overlap / 100), ("tile_batch_size", tile_batch_size)):
        if key not in available:
            raise ValueError(f"Installed pipeline does not support {key}")
        options[key] = value
    return options


def load_pipeline(folder, device, dtype, gguf_weights=None):
    if gguf_weights is not None:
        try:
            from kandinsky_image_sr.quantization import load_quantized_pipeline
            return load_quantized_pipeline(str(folder), gguf_weights, device)
        except ImportError as exc:
            raise RuntimeError(
                "O Python configurado para o Kandinsky precisa do runtime ImageSR com suporte GGUF "
                "(kandinsky-image-sr[gguf])."
            ) from exc

    from kandinsky_image_sr import KandinskyImageSRPipeline
    return KandinskyImageSRPipeline.from_pretrained(
        str(folder), dtype=dtype, local_files_only=True
    ).to(device)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model-dir", required=True)
    parser.add_argument("--gguf-weights", type=Path)
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--report", help="JSON de execução concluída")
    parser.add_argument("--stages", help="Registro temporário das etapas")
    parser.add_argument("--device", choices=("auto","cuda","cpu"), default="auto")
    parser.add_argument("--creativity", type=int, choices=range(9), default=0)
    parser.add_argument("--factor", type=int, choices=(1,2,4), default=1)
    parser.add_argument("--overlap", type=int, choices=(10,25,50), default=25)
    parser.add_argument("--tile-batch-size", type=int, choices=(1,2), default=1)
    args = parser.parse_args()
    os.environ["HF_HUB_OFFLINE"] = "1"
    os.environ["TRANSFORMERS_OFFLINE"] = "1"
    os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"
    mark_stage(args.stages, "imports")
    import torch
    from PIL import Image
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
        if opened.width * opened.height * args.factor ** 2 > 32_000_000:
            raise ValueError("Output exceeds 32 megapixels")
        image = opened.convert("RGB")
    started = time.monotonic()
    mark_stage(args.stages, "load")
    print("Loading model",flush=True)
    pipe = load_pipeline(folder, device, dtype, args.gguf_weights)
    options = pipeline_options(pipe, args.factor, args.creativity,
                               args.overlap, args.tile_batch_size)
    loaded = time.monotonic()
    mark_stage(args.stages, "infer")
    print("Running inference",flush=True)
    with torch.inference_mode():
        output = pipe(image, **options).images[0]
    if device == "cuda":
        mark_stage(args.stages, "sync")
        torch.cuda.synchronize()
    inferred = time.monotonic()
    if output.size != (image.width * args.factor, image.height * args.factor):
        raise ValueError("Unexpected output size")
    mark_stage(args.stages, "save")
    output.convert("RGB").save(args.output,format="PNG")
    report = {"schema": 1, "ok": True, "model": "kandinsky-imagesr",
              "factor": args.factor, "device": device, "creativity": args.creativity,
              "variant": "gguf" if args.gguf_weights is not None else "bf16",
              "overlap": args.overlap, "tile_batch_size": args.tile_batch_size,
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
