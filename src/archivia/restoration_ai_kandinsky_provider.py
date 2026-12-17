"""Invoke the configured local Python and exchange PNG files in a temporary directory."""
import os
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile
import time

from .restoration_ai import AiJobResult, ImageData, JobCancelled
from .restoration_ai_diagnostics import inspect_bundle


def read_execution_report(path, *, width, height, creativity, device, factor=1,
                          overlap=25, tile_batch_size=1, variant="bf16"):
    if path.stat().st_size > 16384:
        raise ValueError("Relatório de inferência excede o limite.")
    report = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(report, dict):
        raise ValueError("Relatório de inferência inválido.")
    expected = {"schema": 1, "ok": True, "model": "kandinsky-imagesr",
                "factor": factor, "width": width, "height": height,
                "creativity": creativity, "overlap": overlap, "tile_batch_size": tile_batch_size,
                "variant": variant}
    if any(type(report.get(k)) is not type(v) or report[k] != v for k,v in expected.items()):
        raise ValueError("Relatório incompatível com a solicitação.")
    if report.get("device") not in ("cpu","cuda") or (device != "auto" and report["device"] != device):
        raise ValueError("Dispositivo da inferência incompatível.")
    timings = {}
    for key in ("load_seconds","inference_seconds","elapsed_seconds"):
        value = report.get(key)
        if type(value) not in (int,float) or not math.isfinite(value) or value < 0:
            raise ValueError("Tempo de execução inválido.")
        timings[key] = value
    if timings["load_seconds"] + timings["inference_seconds"] > timings["elapsed_seconds"] + .002:
        raise ValueError("Tempos de execução inconsistentes.")
    return {**expected, "device": report["device"], **timings}


RUNNER_STAGES = ("imports", "load", "infer", "sync", "save", "exit")


def read_runner_stages(path, seen, trace):
    """Read a small stage file without retaining model stdout in the trace."""
    try:
        with path.open("rb") as stream:
            data = stream.read(4097)
    except OSError:
        return seen
    if len(data) > 4096:
        raise ValueError("Registro de etapas excede o limite.")
    lines = data.split(b"\n")[:-1]
    for line in lines[seen:]:
        stage = line.decode("ascii").strip()
        if stage not in RUNNER_STAGES:
            raise ValueError("Etapa do runner inválida.")
        if trace is not None:
            trace.mark(stage)
    return len(lines)


def stop_process(process):
    """Stop only the launched process tree (Windows venv may use a launcher)."""
    if process.poll() is not None:
        return
    if os.name == "nt":
        system_root = Path(os.environ.get("SystemRoot", r"C:\Windows"))
        try:
            subprocess.run([str(system_root/"System32"/"taskkill.exe"),
                            "/PID", str(process.pid), "/T", "/F"],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                           timeout=10, check=False,
                           creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0))
        except (OSError, subprocess.TimeoutExpired):
            pass
    if process.poll() is None:
        process.kill()
    process.wait(timeout=10)


class KandinskyProvider:
    def __init__(self, preference, *, creativity=0, overlap=25, tile_batch_size=1, timeout=1800, trace=None):
        self.preference = preference
        if type(creativity) is not int or not 0 <= creativity <= 8:
            raise ValueError('Criatividade inválida.')
        if type(overlap) is not int or overlap not in (10,25,50):
            raise ValueError('Sobreposição inválida.')
        if type(tile_batch_size) is not int or tile_batch_size not in (1,2):
            raise ValueError('Quantidade de blocos inválida.')
        self.creativity = creativity
        self.overlap = overlap
        self.tile_batch_size = tile_batch_size
        self.timeout = timeout
        self.trace = trace

    def _mark(self, stage, **kwargs):
        if self.trace is not None:
            self.trace.mark(stage, **kwargs)

    def check(self, model_dir):
        if not self.preference.enabled:
            return False, "Integração desabilitada."
        executable = Path(self.preference.python_executable or sys.executable)
        if not executable.is_absolute() or not executable.is_file():
            return False, "Executável Python não encontrado."
        report = self._inspect_bundle(model_dir)
        if not report["ok"] or 1 not in report["factors"]:
            return False, "Modelo incompatível ou incompleto: " + "; ".join(report["errors"])
        return True, "Arquivos locais validados; inferência ainda não verificada."

    def _inspect_bundle(self, model_dir):
        weights = self.preference.gguf_weights if self.preference.variant == "gguf" else None
        return inspect_bundle(str(model_dir), gguf_weights=weights)

    def run(self, request, model_dir, cancel, progress):
        from PIL import Image
        request.validate()
        if request.model_id != "kandinsky-imagesr" or request.task not in ("smart_cleanup","image_upscale") or request.mask is not None:
            raise ValueError("Solicitação Kandinsky incompatível.")
        factor = request.factor
        bundle = self._inspect_bundle(model_dir)
        if not bundle["ok"]:
            raise ValueError("Modelo incompatível ou incompleto: " + "; ".join(bundle["errors"]))
        if factor not in bundle["factors"]:
            raise ValueError("Fator indisponível nos pesos locais.")
        if cancel.is_set():
            raise JobCancelled("AI job cancelled")
        runner = Path(__file__).with_name("restoration_ai_kandinsky_runner.py")
        executable = self.preference.python_executable or sys.executable
        data = request.image
        size = (data.width*factor, data.height*factor)
        mode = "RGBA" if data.channels == 4 else "RGB"
        original = Image.frombytes(mode,(data.width,data.height),data.pixels)
        with tempfile.TemporaryDirectory(prefix="archivia-kandinsky-") as tmp:
            folder = Path(tmp)
            source, target = folder/"input.png", folder/"output.png"
            report_path = folder/"report.json"
            stage_path = folder/"stages.txt"
            original.convert("RGB").save(source)
            command = [executable,str(runner),"--model-dir",str(model_dir),
                       "--input",str(source),"--output",str(target),"--report",str(report_path),"--stages",str(stage_path),"--device",
                       self.preference.device,"--creativity",str(self.creativity),
                       "--factor",str(factor),"--overlap",str(self.overlap),
                       "--tile-batch-size",str(self.tile_batch_size)]
            if self.preference.variant == "gguf":
                command.extend(("--gguf-weights", self.preference.gguf_weights))
            env = os.environ.copy()
            env.update(HF_HUB_OFFLINE="1",TRANSFORMERS_OFFLINE="1",
                       HF_HUB_DISABLE_TELEMETRY="1",PYTHONUNBUFFERED="1")
            progress(5,"Carregando Kandinsky e processando imagem...")
            self._mark("launch")
            with (folder/"process.log").open("w+b") as log:
                process = subprocess.Popen(command,stdout=log,stderr=subprocess.STDOUT,
                                           env=env,cwd=tmp,shell=False,
                                           creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0))
                try:
                    deadline = time.monotonic()+self.timeout
                    seen = 0
                    while process.poll() is None:
                        seen = read_runner_stages(stage_path, seen, self.trace)
                        if cancel.wait(.2):
                            raise JobCancelled("Processamento cancelado.")
                        if time.monotonic() >= deadline:
                            raise TimeoutError("Tempo limite de inferência excedido.")
                    if cancel.is_set():
                        raise JobCancelled("Processamento cancelado.")
                    read_runner_stages(stage_path, seen, self.trace)
                    if process.returncode:
                        log.seek(max(0,log.seek(0,2)-8000))
                        raise RuntimeError(log.read().decode("utf-8",errors="replace"))
                finally:
                    if process.poll() is None:
                        self._mark("stopping")
                        stop_process(process)
            self._mark("receive")
            metadata = read_execution_report(report_path, width=size[0], height=size[1],
                                             creativity=self.creativity, device=self.preference.device,
                                             factor=factor, overlap=self.overlap, tile_batch_size=self.tile_batch_size,
                                             variant=self.preference.variant)
            with Image.open(target) as output:
                if output.size != size or output.format != "PNG":
                    raise ValueError("Unexpected output format or dimensions")
                result = output.convert("RGB")
            if mode == "RGBA":
                reference = original if factor == 1 else original.resize(size, Image.Resampling.NEAREST)
                alpha = reference.getchannel("A")
                result.putalpha(alpha)
                result.paste(reference,mask=alpha.point(lambda a:255 if a==0 else 0))
            progress(100,"Inferência concluída.")
            return AiJobResult(ImageData(size[0],size[1],data.channels,result.tobytes()), metadata)
