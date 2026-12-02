"""Big-LaMa provider for same-resolution masked reconstruction."""
import json
import math
import os
from pathlib import Path
import subprocess
import tempfile
import time

from .restoration_ai import AiJobResult, ImageData, JobCancelled
from .restoration_ai_lama_masks import context_bounds
from .restoration_ai_kandinsky_provider import stop_process


def validate_report(path, width, height, masked_pixels, device):
    if path.stat().st_size > 16384:
        raise ValueError("Relatório LaMa acima do limite.")
    report = json.loads(path.read_text(encoding="utf-8"))
    expected = dict(schema=1,ok=True,model="lama",factor=1,width=width,
                    height=height,masked_pixels=masked_pixels)
    if not isinstance(report,dict) or any(
            type(report.get(k)) is not type(v) or report[k]!=v
            for k,v in expected.items()):
        raise ValueError("Relatório LaMa incompatível.")
    if report.get("device") not in ("cpu","cuda") or (
            device!="auto" and report["device"]!=device):
        raise ValueError("Dispositivo LaMa incompatível.")
    timings = {}
    for key in ("load_seconds","inference_seconds","elapsed_seconds"):
        value = report.get(key)
        if type(value) not in (int,float) or not math.isfinite(value) or value<0:
            raise ValueError("Tempo de execução inválido.")
        timings[key]=value
    if timings["load_seconds"]+timings["inference_seconds"]>timings["elapsed_seconds"]+.002:
        raise ValueError("Tempos inconsistentes.")
    peak=report.get("peak_vram_bytes")
    if type(peak) is not int or peak<0:
        raise ValueError("Relatório de VRAM inválido.")
    return dict(expected,**timings,device=report["device"],peak_vram_bytes=peak)


class LamaProvider:
    def __init__(self, preference, *, margin=128, timeout=1800, trace=None):
        if margin is not None and (type(margin) is not int or margin not in (64,128,256)):
            raise ValueError("Margem inválida.")
        self.preference=preference
        self.margin=margin
        self.timeout=timeout
        self.trace=trace

    def _mark(self,stage):
        if self.trace is not None:
            self.trace.mark(stage)

    def check(self,model_dir):
        if not self.preference.enabled:
            return False,"Integração desabilitada."
        executable=Path(self.preference.python_executable)
        if not executable.is_absolute() or not executable.is_file():
            return False,"Configure o Python exclusivo do LaMa."
        weights=Path(model_dir)/"big-lama.pt"
        if not weights.is_file():
            return False,"big-lama.pt não encontrado."
        return True,"Arquivos encontrados; SHA-256 verificado antes da inferência."

    def run(self,request,model_dir,cancel,progress):
        import numpy as np
        from PIL import Image
        request.validate()
        if request.model_id!="lama" or request.task!="photo_inpainting":
            raise ValueError("Solicitação LaMa incompatível.")
        ready,reason=self.check(model_dir)
        if not ready:
            raise ValueError(reason)
        if cancel.is_set():
            raise JobCancelled("Processamento cancelado.")
        data=request.image
        source=np.frombuffer(data.pixels,dtype=np.uint8).reshape(data.height,data.width,data.channels)
        mask=np.frombuffer(request.mask,dtype=np.uint8).reshape(data.height,data.width)==255
        if data.channels==4:
            mask &= source[:,:,3]>0
        if not mask.any() or mask.all():
            raise ValueError("Máscara sem região válida ou sem contexto.")
        y0,y1,x0,x1=context_bounds(mask,self.margin)
        crop=source[y0:y1,x0:x1,:3]
        local_mask=mask[y0:y1,x0:x1]
        runner=Path(__file__).with_name("restoration_ai_lama_runner.py")
        with tempfile.TemporaryDirectory(prefix="archivia-lama-") as tmp:
            folder=Path(tmp)
            image,mask_file,target,report=(folder/name for name in
                ("input.png","mask.png","output.png","report.json"))
            Image.fromarray(crop).save(image)
            Image.fromarray(local_mask.astype(np.uint8)*255).save(mask_file)
            stages=folder/"stages.txt"
            command=[self.preference.python_executable,str(runner),
                     "--model",str(Path(model_dir)/"big-lama.pt"),
                     "--input",str(image),"--mask",str(mask_file),
                     "--output",str(target),"--report",str(report),
                     "--device",self.preference.device,"--stages",str(stages)]
            env=os.environ.copy()
            env.update(HF_HUB_OFFLINE="1",TRANSFORMERS_OFFLINE="1",
                       HF_HUB_DISABLE_TELEMETRY="1",PYTHONUNBUFFERED="1")
            progress(5,"Iniciando reconstrução LaMa...")
            self._mark("launch")
            with (folder/"process.log").open("w+b") as log:
                process=subprocess.Popen(command,stdout=log,stderr=subprocess.STDOUT,
                    cwd=tmp,env=env,shell=False,
                    creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0))
                try:
                    deadline=time.monotonic()+self.timeout
                    observed=0
                    def observe():
                        nonlocal observed
                        if not stages.is_file():
                            return
                        with stages.open("r", encoding="utf-8") as stream:
                            lines=stream.read(4096).splitlines(keepends=True)
                        complete=[line.strip() for line in lines if line.endswith("\n")]
                        for stage in complete[observed:]:
                            if stage in ("imports","load","infer","sync","save","exit"):
                                self._mark(stage)
                        observed=len(complete)
                    while process.poll() is None:
                        observe()
                        if cancel.wait(.2):
                            raise JobCancelled("Processamento cancelado.")
                        if time.monotonic()>=deadline:
                            raise TimeoutError("Tempo limite LaMa excedido.")
                    observe()
                    if cancel.is_set():
                        raise JobCancelled("Processamento cancelado.")
                    if process.returncode:
                        log.seek(max(0,log.seek(0,2)-8000))
                        raise RuntimeError(log.read().decode("utf-8",errors="replace"))
                finally:
                    if process.poll() is None:
                        self._mark("stopping")
                        stop_process(process)
            self._mark("receive")
            metadata=validate_report(report,x1-x0,y1-y0,int(local_mask.sum()),
                                     self.preference.device)
            with Image.open(target) as output:
                if output.format!="PNG" or output.size!=(x1-x0,y1-y0):
                    raise ValueError("Saída LaMa incompatível.")
                neural=np.array(output.convert("RGB"))
            result=source.copy()
            result[y0:y1,x0:x1,:3][local_mask]=neural[local_mask]
            metadata.update(crop_width=x1-x0,crop_height=y1-y0,
                            width=data.width,height=data.height,
                            context_margin=self.margin if self.margin is not None else -1)
            progress(100,"Reconstrução concluída.")
            return AiJobResult(ImageData(data.width,data.height,data.channels,result.tobytes()),metadata)
