"""Synthetic providers and isolated settings for restoration AI tests."""
import tempfile
import unittest
from pathlib import Path
from threading import Event

from archivia.restoration_ai import (ImageData, AiJobRequest, AiJobResult,
    ModelRegistry, AiJobRunner, JobCancelled)
from archivia.restoration_ai_preferences import (
    ModelPreference, inspect_preference, load_preference, save_preference)


class SyntheticProvider:
    def check(self, folder):
        return True, "Synthetic provider"

    def run(self, request, folder, cancel, progress):
        progress(50, "Synthetic processing")
        w,h,c = request.image.width*request.factor,request.image.height*request.factor,request.image.channels
        return AiJobResult(ImageData(w,h,c,bytes(w*h*c)))


class BlockingProvider(SyntheticProvider):
    def __init__(self):
        self.started = Event()
        self.release = Event()

    def run(self, request, folder, cancel, progress):
        self.started.set()
        if not self.release.wait(5):
            raise RuntimeError("Test synchronization timed out")
        return super().run(request,folder,cancel,progress)


class AiTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.image = ImageData(2,3,3,bytes(18))
        self.request = AiJobRequest("kandinsky-imagesr","image_upscale",self.image,2)

    def test_request_validation(self):
        self.request.validate()
        for request in (
            AiJobRequest("kandinsky-imagesr","image_upscale",self.image,3),
            AiJobRequest("kandinsky-imagesr","image_upscale",self.image,True),
            AiJobRequest("lama","photo_inpainting",self.image),
            AiJobRequest("lama","photo_inpainting",self.image,mask=bytes([1]*6)),
            AiJobRequest("old-photo","smart_cleanup",ImageData(2,3,3,b"")),
        ):
            with self.assertRaises(ValueError):
                request.validate()

    def test_registry_without_provider(self):
        registry = ModelRegistry()
        self.assertFalse(registry.status("kandinsky-imagesr",str(self.folder))[0])
        with self.assertRaises(RuntimeError):
            registry.resolve(self.request,str(self.folder))

    def test_task_mismatch(self):
        registry = ModelRegistry({"lama":SyntheticProvider()})
        with self.assertRaises(ValueError):
            registry.resolve(AiJobRequest("lama","image_upscale",self.image,2),str(self.folder))

    def test_runner_output_and_progress(self):
        runner = AiJobRunner(ModelRegistry({"kandinsky-imagesr":SyntheticProvider()}))
        self.addCleanup(runner.close)
        events = []
        result = runner.submit(self.request,str(self.folder),lambda p,m: events.append(p)).result(timeout=5)
        self.assertEqual((result.image.width,result.image.height),(4,6))
        self.assertEqual(events,[50])

    def test_runner_busy_and_cancel(self):
        provider = BlockingProvider()
        runner = AiJobRunner(ModelRegistry({"kandinsky-imagesr":provider}))
        self.addCleanup(runner.close)
        self.addCleanup(provider.release.set)
        future = runner.submit(self.request,str(self.folder))
        self.assertTrue(provider.started.wait(5))
        with self.assertRaises(RuntimeError):
            runner.submit(self.request,str(self.folder))
        runner.cancel()
        provider.release.set()
        with self.assertRaises(JobCancelled):
            future.result(timeout=5)

    def test_preference_availability(self):
        for preference in (ModelPreference(),ModelPreference(True,str(self.folder/"missing")),
                           ModelPreference(True,str(self.folder),str(self.folder/"missing-python"))):
            self.assertFalse(inspect_preference("kandinsky-imagesr",preference)[0])
        pref = ModelPreference(True,str(self.folder),device="cuda")
        self.assertFalse(inspect_preference("kandinsky-imagesr",pref)[0])
        registry = ModelRegistry({"kandinsky-imagesr":SyntheticProvider()})
        self.assertTrue(inspect_preference("kandinsky-imagesr",pref,registry)[0])

    def test_preference_roundtrip(self):
        try:
            from PySide6.QtCore import QSettings
        except ImportError:
            self.skipTest("Optional Qt unavailable")
        settings = QSettings(str(self.folder/"test.ini"),QSettings.Format.IniFormat)
        pref = ModelPreference(True,str(self.folder),device="cuda")
        save_preference("kandinsky-imagesr",pref,settings)
        reopened = QSettings(str(self.folder/"test.ini"),QSettings.Format.IniFormat)
        self.assertEqual(load_preference("kandinsky-imagesr",reopened),pref)
        weights = str(self.folder / "test-Q8_0.gguf")
        gguf = ModelPreference(True, str(self.folder), device="cuda", variant="gguf", gguf_weights=weights)
        save_preference("kandinsky-imagesr", gguf, settings)
        reopened.sync()
        self.assertEqual(load_preference("kandinsky-imagesr", reopened), gguf)
        bf16 = ModelPreference(True, str(self.folder), device="cuda", gguf_weights=weights)
        save_preference("kandinsky-imagesr", bf16, settings)
        reopened.sync()
        self.assertEqual(load_preference("kandinsky-imagesr", reopened), bf16)
        self.assertEqual(load_preference("lama",reopened),ModelPreference())
        with self.assertRaises(ValueError):
            save_preference("lama",ModelPreference(True,"relative/path"),settings)
