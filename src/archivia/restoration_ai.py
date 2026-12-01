"""Local AI job contracts, model registry and single-worker execution."""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path
from threading import Event
from typing import Callable, Protocol

MAX_INPUT_PIXELS = 8_000_000
MAX_OUTPUT_PIXELS = 32_000_000


@dataclass(frozen=True)
class ModelSpec:
    identifier: str
    title: str
    task: str


MODELS = (
    ModelSpec("kandinsky-imagesr", "Kandinsky ImageSR 2.0", "image_upscale"),
    ModelSpec("realesrgan", "Real-ESRGAN", "image_upscale"),
    ModelSpec("lama", "LaMa", "photo_inpainting"),
    ModelSpec("old-photo", "Bringing Old Photos Back to Life", "smart_cleanup"),
)


@dataclass(frozen=True)
class ImageData:
    width: int
    height: int
    channels: int
    pixels: bytes

    def validate(self, limit):
        if any(type(n) is not int or n < 1 for n in (self.width,self.height)):
            raise ValueError("Invalid image dimensions")
        if type(self.channels) is not int or self.channels not in (3,4):
            raise ValueError("Expected RGB or RGBA")
        if self.width*self.height > limit:
            raise ValueError("Image exceeds pixel limit")
        if not isinstance(self.pixels,bytes) or len(self.pixels) != self.width*self.height*self.channels:
            raise ValueError("Invalid image buffer")


@dataclass(frozen=True)
class AiJobRequest:
    model_id: str
    task: str
    image: ImageData
    factor: int = 1
    mask: bytes | None = None

    def validate(self):
        self.image.validate(MAX_INPUT_PIXELS)
        if self.task == "image_upscale":
            if type(self.factor) is not int or self.factor not in (2,4) or self.mask is not None:
                raise ValueError("Upscale requires factor 2 or 4 and no mask")
            if self.image.width*self.image.height*self.factor**2 > MAX_OUTPUT_PIXELS:
                raise ValueError("Upscale output exceeds pixel limit")
        elif self.task in ("photo_inpainting","smart_cleanup"):
            if type(self.factor) is not int or self.factor != 1:
                raise ValueError("Restoration must retain dimensions")
            if self.mask is not None and (not isinstance(self.mask,bytes) or
                    len(self.mask) != self.image.width*self.image.height or
                    any(value not in (0,255) for value in self.mask)):
                raise ValueError("Expected binary mask")
            if self.task == "photo_inpainting" and (self.mask is None or not any(self.mask)):
                raise ValueError("Inpainting requires a nonempty mask")
        else:
            raise ValueError("Unknown AI task")


@dataclass(frozen=True)
class AiJobResult:
    image: ImageData
    metadata: dict | None = None


class LocalAiProvider(Protocol):
    def check(self, model_dir: Path) -> tuple[bool,str]: ...
    def run(self, request: AiJobRequest, model_dir: Path,
            cancel: Event, progress: Callable[[int,str],None]) -> AiJobResult: ...


class ModelRegistry:
    def __init__(self, providers=None):
        self._providers = dict(providers or {})
        self._specs = {spec.identifier:spec for spec in MODELS}

    def status(self, identifier, directory):
        if identifier not in self._specs:
            raise ValueError("Unknown model")
        if not directory:
            return False,"Pasta do modelo não configurada."
        folder = Path(directory)
        if not folder.is_absolute() or not folder.is_dir():
            return False,"Pasta local não encontrada."
        provider = self._providers.get(identifier)
        if provider is None:
            return False,"Pasta encontrada; integração do modelo pendente."
        return provider.check(folder)

    def resolve(self, request, directory):
        request.validate()
        spec = self._specs.get(request.model_id)
        if spec is None or (spec.task != request.task and not (
                spec.identifier == "kandinsky-imagesr" and request.task == "smart_cleanup")):
            raise ValueError("Model and task do not match")
        ready, reason = self.status(spec.identifier,directory)
        if not ready:
            raise RuntimeError(reason)
        return self._providers[spec.identifier],Path(directory)


class JobCancelled(RuntimeError):
    pass


class AiJobRunner:
    """One active job per runner. Cancellation is cooperative."""
    def __init__(self, registry):
        self.registry = registry
        self._pool = ThreadPoolExecutor(max_workers=1,thread_name_prefix="archivia-ai")
        self._future = None
        self._cancel = None

    def submit(self, request, directory, progress=None):
        if self._future is not None and not self._future.done():
            raise RuntimeError("AI job already running")
        provider,folder = self.registry.resolve(request,directory)
        cancel = self._cancel = Event()
        def check_cancel():
            if cancel.is_set():
                raise JobCancelled("AI job cancelled")
        def report(percent,message):
            check_cancel()
            if type(percent) is not int or not 0 <= percent <= 100:
                raise ValueError("Invalid progress")
            if progress is not None:
                progress(percent,str(message))
        def work():
            check_cancel()
            result = provider.run(request,folder,cancel,report)
            check_cancel()
            if not isinstance(result,AiJobResult):
                raise ValueError("Invalid AI result")
            result.image.validate(MAX_OUTPUT_PIXELS)
            expected = (request.image.width*request.factor,request.image.height*request.factor,
                        request.image.channels)
            if (result.image.width,result.image.height,result.image.channels) != expected:
                raise ValueError("Unexpected AI output shape")
            return result
        self._future = self._pool.submit(work)
        return self._future

    def cancel(self):
        if self._cancel is not None:
            self._cancel.set()

    def close(self):
        self.cancel()
        self._pool.shutdown(wait=True,cancel_futures=True)
