"""Invoke the configured local Python and exchange PNG files in a temporary directory."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time

from .restoration_ai import AiJobResult, ImageData, JobCancelled
from .restoration_ai_diagnostics import inspect_bundle


class KandinskyProvider:
    def __init__(self, preference, *, creativity=0, timeout=1800):
        self.preference = preference
        self.creativity = creativity
        self.timeout = timeout

    def check(self, model_dir):
        if not self.preference.enabled:
            return False, "Integração desabilitada."
        executable = Path(self.preference.python_executable or sys.executable)
        if not executable.is_absolute() or not executable.is_file():
            return False, "Executável Python não encontrado."
        report = inspect_bundle(str(model_dir))
        if not report["ok"] or 1 not in report["factors"]:
            return False, "Modelo incompatível ou incompleto: " + "; ".join(report["errors"])
        return True, "Arquivos locais validados; inferência ainda não verificada."

    def run(self, request, model_dir, cancel, progress):
        from PIL import Image
        request.validate()
        if request.task != "smart_cleanup" or request.factor != 1 or request.mask is not None:
            raise ValueError("Kandinsky supports only unmasked 1x in this integration")
        if cancel.is_set():
            raise JobCancelled("AI job cancelled")
        runner = Path(__file__).with_name("restoration_ai_kandinsky_runner.py")
        executable = self.preference.python_executable or sys.executable
        data = request.image
        mode = "RGBA" if data.channels == 4 else "RGB"
        original = Image.frombytes(mode,(data.width,data.height),data.pixels)
        with tempfile.TemporaryDirectory(prefix="archivia-kandinsky-") as tmp:
            folder = Path(tmp)
            source, target = folder/"input.png", folder/"output.png"
            original.convert("RGB").save(source)
            command = [executable,str(runner),"--model-dir",str(model_dir),
                       "--input",str(source),"--output",str(target),"--device",
                       self.preference.device,"--creativity",str(self.creativity)]
            env = os.environ.copy()
            env.update(HF_HUB_OFFLINE="1",TRANSFORMERS_OFFLINE="1",
                       HF_HUB_DISABLE_TELEMETRY="1",PYTHONUNBUFFERED="1")
            progress(5,"Carregando Kandinsky e processando imagem...")
            with (folder/"process.log").open("w+b") as log:
                process = subprocess.Popen(command,stdout=log,stderr=subprocess.STDOUT,
                                           env=env,cwd=tmp,shell=False,
                                           creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0))
                try:
                    deadline = time.monotonic()+self.timeout
                    while process.poll() is None:
                        if cancel.wait(.2):
                            raise JobCancelled("Processamento cancelado.")
                        if time.monotonic() >= deadline:
                            raise TimeoutError("Tempo limite de inferência excedido.")
                    if cancel.is_set():
                        raise JobCancelled("Processamento cancelado.")
                    if process.returncode:
                        log.seek(max(0,log.seek(0,2)-8000))
                        raise RuntimeError(log.read().decode("utf-8",errors="replace"))
                finally:
                    if process.poll() is None:
                        process.kill()
                        process.wait()
            with Image.open(target) as output:
                if output.size != original.size or output.format != "PNG":
                    raise ValueError("Unexpected output format or dimensions")
                result = output.convert("RGB")
            if mode == "RGBA":
                result.putalpha(original.getchannel("A"))
                result.paste(original,mask=original.getchannel("A").point(lambda a:255 if a==0 else 0))
            progress(100,"Inferência concluída.")
            return AiJobResult(ImageData(data.width,data.height,data.channels,result.tobytes()))
