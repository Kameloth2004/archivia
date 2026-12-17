"""Inspect a local Kandinsky Diffusers bundle and explicitly probe its runtime.

Can be invoked directly with the Python executable selected by the user.
"""
from __future__ import annotations

import argparse
import importlib
import json
import os
from pathlib import Path
import sys

MAX_JSON = 1_048_576
MAX_HEADER = 32 * 1024 * 1024
COMPONENTS = ("transformer", "vae")


def read_json(path):
    with path.open("rb") as stream:
        raw = stream.read(MAX_JSON + 1)
    if len(raw) > MAX_JSON:
        raise ValueError("JSON acima do limite")
    value = json.loads(raw)
    if not isinstance(value, dict):
        raise ValueError("JSON deve conter um objeto")
    return value


def inspect_weights(path):
    """Check SafeTensors header and contiguous data ranges, not tensor contents."""
    with path.open("rb") as stream:
        size = os.fstat(stream.fileno()).st_size
        length = int.from_bytes(stream.read(8), "little")
        if not 2 <= length <= MAX_HEADER or length > size-8:
            raise ValueError("Cabeçalho SafeTensors inválido")
        header = json.loads(stream.read(length))
    if not isinstance(header,dict):
        raise ValueError("Cabeçalho SafeTensors inválido")
    spans = []
    for key, value in header.items():
        if key == "__metadata__":
            continue
        if not isinstance(value,dict):
            raise ValueError("Tensor inválido")
        offsets = value.get("data_offsets")
        if (not isinstance(offsets,list) or len(offsets)!=2 or
                any(type(n) is not int for n in offsets) or not 0 <= offsets[0] <= offsets[1]):
            raise ValueError("Intervalo de tensor inválido")
        spans.append(tuple(offsets))
    if not spans:
        raise ValueError("Arquivo sem tensores")
    end = 0
    for start, stop in sorted(spans):
        if start != end:
            raise ValueError("Intervalos de dados inconsistentes")
        end = stop
    if end != size-8-length:
        raise ValueError("Arquivo incompleto ou tamanho inconsistente")
    return size


def inspect_bundle(directory, *, gguf_weights=None):
    root = Path(directory)
    report = {"ok":False, "factors":[], "files":[], "errors":[]}
    if not root.is_absolute() or not root.is_dir():
        report["errors"].append("Pasta absoluta do modelo não encontrada.")
        return report
    try:
        index = read_json(root/"model_index.json")
        if index.get("_class_name") != "KandinskyImageSRPipeline":
            raise ValueError("Pipeline diferente de KandinskyImageSRPipeline")
        factors = index.get("upscale_factors",[])
        report["factors"] = sorted({v for v in factors if type(v) is int and v in (1,2,4)}) if isinstance(factors,list) else []
        report["transformer_class"] = str(index.get("transformer",""))
        if not report["factors"]:
            report["errors"].append("Fatores não declarados no manifesto; revisar versão local.")
    except (OSError,ValueError,TypeError) as exc:
        report["errors"].append("model_index.json: "+str(exc))
    for component in COMPONENTS:
        try:
            read_json(root/component/"config.json")
        except (OSError,ValueError) as exc:
            report["errors"].append(component+"/config.json: "+str(exc))
        if component == "transformer" and gguf_weights is not None:
            continue
        relative = component+"/diffusion_pytorch_model.safetensors"
        try:
            size = inspect_weights(root/relative)
            report["files"].append({"name":relative,"bytes":size})
        except (OSError,ValueError,TypeError) as exc:
            report["errors"].append(relative+": "+str(exc))
    if gguf_weights is not None:
        weights = Path(gguf_weights)
        try:
            if not weights.is_absolute() or weights.suffix.lower() != ".gguf" or not weights.is_file():
                raise ValueError("Selecione um arquivo GGUF local com caminho absoluto.")
            with weights.open("rb") as stream:
                if stream.read(4) != b"GGUF" or os.fstat(stream.fileno()).st_size <= 24:
                    raise ValueError("Cabeçalho GGUF inválido ou arquivo incompleto.")
                report["files"].append({"name": weights.name, "bytes": os.fstat(stream.fileno()).st_size})
        except (OSError, ValueError) as exc:
            report["errors"].append("Transformer GGUF: " + str(exc))
    report["ok"] = not report["errors"]
    return report


def probe_runtime(device="auto"):
    result = {"python":sys.version.split()[0],"executable":sys.executable,
              "packages":{},"errors":[],"cuda":False,"gpu":None,"bf16":False,
              "vram_bytes":None,"device":device}
    for name in ("torch","diffusers","PIL","safetensors","kandinsky_image_sr"):
        try:
            module = importlib.import_module(name)
            from importlib.metadata import version, PackageNotFoundError
            try:
                package_version = version({"PIL":"Pillow","kandinsky_image_sr":"kandinsky-image-sr"}.get(name,name))
            except PackageNotFoundError:
                package_version = getattr(module,"__version__","unknown")
            result["packages"][name] = str(package_version)
            if name == "torch":
                result["cuda_build"] = str(module.version.cuda)
                result["cuda"] = bool(module.cuda.is_available())
                if result["cuda"]:
                    result["gpu"] = module.cuda.get_device_name(0)
                    result["vram_bytes"] = int(module.cuda.get_device_properties(0).total_memory)
                    result["bf16"] = bool(module.cuda.is_bf16_supported())
            if name == "kandinsky_image_sr":
                if not callable(getattr(module,"KandinskyImageSRPipeline",None)):
                    raise RuntimeError("KandinskyImageSRPipeline indisponível")
        except Exception as exc:
            result["errors"].append(name+": "+type(exc).__name__+": "+str(exc)[:400])
    result["selected_device"] = ("cuda" if result["cuda"] else "cpu") if device=="auto" else device
    if result["selected_device"]=="cuda" and not result["cuda"]:
        result["errors"].append("CUDA solicitado, mas indisponível.")
    if result["selected_device"]=="cuda" and not result["bf16"]:
        result["errors"].append("Suporte BF16 não confirmado para o modelo padrão.")
    result["ok"] = not result["errors"]
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model-dir",required=True)
    parser.add_argument("--device",choices=("auto","cuda","cpu"),default="auto")
    parser.add_argument("--runtime",action="store_true")
    args = parser.parse_args()
    report = {"bundle":inspect_bundle(args.model_dir)}
    if args.runtime:
        os.environ["HF_HUB_OFFLINE"]="1"
        os.environ["TRANSFORMERS_OFFLINE"]="1"
        os.environ["HF_HUB_DISABLE_TELEMETRY"]="1"
        report["runtime"]=probe_runtime(args.device)
    print(json.dumps(report,ensure_ascii=True))
    return 0 if report["bundle"]["ok"] and report.get("runtime",{"ok":True})["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
