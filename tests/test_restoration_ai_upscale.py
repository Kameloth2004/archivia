"""CPU-only checks for independent Kandinsky output."""
import json
import os
import tempfile
from threading import Event
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from archivia.restoration_ai import AiJobRequest, ImageData
from archivia.restoration_ai_kandinsky_provider import KandinskyProvider, read_execution_report
from archivia.restoration_ai_preferences import ModelPreference
from archivia.restoration_ai_kandinsky_runner import pipeline_options
from archivia.restoration_ai_upscale import prepare_upscale
from archivia.restoration_session import RestorationSession

try:
    import numpy as np
    from PIL import Image
except ImportError:
    np = Image = None


class FakePipeline:
    def __init__(self, baked=False):
        self.config = SimpleNamespace(upscale_factors=[1,2,4])
        self.transformer = SimpleNamespace(config=SimpleNamespace(baked_visual_modulation=baked))

    def __call__(self, image, upscale_factor=1, creativity=0, overlap=.25, tile_batch_size=1):
        raise AssertionError("Only the signature is inspected")


class ContractTests(unittest.TestCase):
    def test_pipeline_factors_and_options(self):
        for factor in (1,2,4):
            self.assertEqual(pipeline_options(FakePipeline(), factor, 4, 25, 1),
                dict(upscale_factor=factor, creativity=4, overlap=.25, tile_batch_size=1))

    def test_baked_batch_restriction(self):
        with self.assertRaises(ValueError):
            pipeline_options(FakePipeline(True), 2, 4, 25, 2)

    def test_unsupported_factor(self):
        with self.assertRaises(ValueError):
            pipeline_options(FakePipeline(), 3, 4, 25, 1)

    def test_report_validation(self):
        report = dict(schema=1, ok=True, model="kandinsky-imagesr", factor=4,
                      width=8, height=12, creativity=4, overlap=25,
                      tile_batch_size=1, device="cuda", variant="gguf", load_seconds=1,
                      inference_seconds=2, elapsed_seconds=3)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/"report.json"
            kwargs = dict(width=8, height=12, creativity=4, device="cuda", factor=4, variant="gguf")
            path.write_text(json.dumps(report), encoding="utf-8")
            self.assertEqual(read_execution_report(path, **kwargs), report)
            for key, value in (("width",9), ("factor",2), ("overlap",50),
                               ("tile_batch_size",2), ("device","cpu"),
                               ("elapsed_seconds",1), ("variant","bf16")):
                path.write_text(json.dumps(dict(report, **{key:value})), encoding="utf-8")
                with self.subTest(key=key), self.assertRaises(ValueError):
                    read_execution_report(path, **kwargs)

    def test_request_limits(self):
        image = ImageData(2,3,3,bytes(18))
        for factor in (2,4):
            AiJobRequest("kandinsky-imagesr","image_upscale",image,factor).validate()
        # The size limit is checked before allocating any output.
        large = ImageData(1500,1500,3,bytes(1500*1500*3))
        with self.assertRaises(ValueError):
            AiJobRequest("kandinsky-imagesr","image_upscale",large,4).validate()


@unittest.skipIf(np is None, "Optional restoration dependencies unavailable")
class UpscaleTests(unittest.TestCase):
    def test_gguf_runs_using_local_base_without_bf16_transformer_weights(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            model = root / "base"
            for component in ("transformer", "vae"):
                (model / component).mkdir(parents=True)
                (model / component / "config.json").write_text("{}", encoding="utf-8")
            (model / "model_index.json").write_text(json.dumps({
                "_class_name": "KandinskyImageSRPipeline", "upscale_factors": [1, 2, 4],
            }), encoding="utf-8")
            header = b'{"test":{"data_offsets":[0,1]}}'
            (model / "vae" / "diffusion_pytorch_model.safetensors").write_bytes(
                len(header).to_bytes(8, "little") + header + b"1"
            )
            weights = root / "weights with spaces-Q8_0.gguf"
            weights.write_bytes(b"GGUF" + bytes(30))
            bf16 = KandinskyProvider(ModelPreference(True, str(model)))
            self.assertFalse(bf16.check(model)[0])
            provider = KandinskyProvider(ModelPreference(
                True, str(model), variant="gguf", gguf_weights=str(weights),
            ))
            self.assertTrue(provider.check(model)[0])

            # Invoke the real worker script using a minimal stand-in for the external runtime.
            (root / "torch.py").write_text(
                "from contextlib import nullcontext as inference_mode\n"
                "bfloat16 = float32 = None\n"
                "class cuda:\n"
                "    is_available = staticmethod(lambda: True)\n"
                "    is_bf16_supported = staticmethod(lambda: True)\n"
                "    synchronize = staticmethod(lambda: None)\n",
                encoding="utf-8",
            )
            package = root / "kandinsky_image_sr"
            package.mkdir()
            (package / "__init__.py").touch()
            (package / "quantization.py").write_text(
                "import os\nfrom pathlib import Path\nfrom types import SimpleNamespace as NS\n"
                "class Pipeline:\n"
                "    config = NS(upscale_factors=[1, 2, 4])\n"
                "    transformer = NS(config=NS(baked_visual_modulation=True))\n"
                "    def __call__(self, image, upscale_factor, creativity, overlap, tile_batch_size):\n"
                "        return NS(images=[image.resize((image.width * upscale_factor, image.height * upscale_factor))])\n"
                "def load_quantized_pipeline(model, weights, device):\n"
                "    assert Path(model).is_absolute() and weights.is_file() and device == 'cuda'\n"
                "    assert os.environ['HF_HUB_OFFLINE'] == '1'\n"
                "    return Pipeline()\n",
                encoding="utf-8",
            )
            image = ImageData(2, 3, 3, bytes(18))
            request = AiJobRequest("kandinsky-imagesr", "image_upscale", image, 2)
            with patch.dict(os.environ, {"PYTHONPATH": str(root)}):
                result = provider.run(request, model, Event(), lambda *_args: None)
            self.assertEqual((result.image.width, result.image.height), (4, 6))
            self.assertEqual(result.metadata["variant"], "gguf")
            self.assertEqual(result.metadata["device"], "cuda")
            weights.write_bytes(b"not gguf")
            self.assertFalse(provider.check(model)[0])

    def test_protection_alpha_and_independent_session(self):
        source = np.array([[[1,2,3,255],[4,5,6,0]],
                           [[7,8,9,128],[10,11,12,255]]], dtype=np.uint8)
        mask = np.array([[True,False],[False,False]])
        session = RestorationSession(source)
        session.stage(source.copy(), "Preview", {})
        pending = session.pending
        for factor in (2,4):
            neural = np.full((2*factor,2*factor,4),99,dtype=np.uint8)
            result = prepare_upscale(session.current,neural,factor,mask)
            expected = np.repeat(np.repeat(source,factor,axis=0),factor,axis=1)
            np.testing.assert_array_equal(result[:factor,:factor],expected[:factor,:factor])
            np.testing.assert_array_equal(result[:factor,factor:],expected[:factor,factor:])
            np.testing.assert_array_equal(result[:,:,3],expected[:,:,3])
            self.assertTrue((result[factor:,:,:3] == 99).all())
            self.assertTrue((neural == 99).all())
            self.assertIs(session.pending,pending)
            self.assertFalse(session.can_undo)
            with self.assertRaises(ValueError):
                session.stage(result,"Upscale",{})
            self.assertIs(session.pending,pending)

    def test_wrong_dimensions_and_mask(self):
        source = np.zeros((2,2,3),dtype=np.uint8)
        neural = np.zeros((4,4,3),dtype=np.uint8)
        with self.assertRaises(ValueError):
            prepare_upscale(source,neural,4)
        with self.assertRaises(ValueError):
            prepare_upscale(source,neural,2,np.zeros((2,2),dtype=np.uint8))

    def test_full_resolution_png_export(self):
        from archivia.restoration_export import export_restored_image
        source = np.zeros((2,3,3),dtype=np.uint8)
        output = prepare_upscale(source,np.full((8,12,3),123,dtype=np.uint8),4)
        with tempfile.TemporaryDirectory() as tmp:
            original = Path(tmp)/"original.png"
            Image.fromarray(source).save(original)
            before = original.read_bytes()
            destination = Path(tmp)/"upscaled.png"
            export_restored_image(output,destination,source=original)
            with Image.open(destination) as image:
                self.assertEqual(image.size,(12,8))
                np.testing.assert_array_equal(np.asarray(image),output)
            self.assertEqual(original.read_bytes(),before)
            with self.assertRaises(FileExistsError):
                export_restored_image(output,destination,source=original)
