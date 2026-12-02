"""CPU-only checks for independent Kandinsky output."""
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from archivia.restoration_ai import AiJobRequest, ImageData
from archivia.restoration_ai_kandinsky_provider import read_execution_report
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
                      tile_batch_size=1, device="cuda", load_seconds=1,
                      inference_seconds=2, elapsed_seconds=3)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/"report.json"
            kwargs = dict(width=8, height=12, creativity=4, device="cuda", factor=4)
            path.write_text(json.dumps(report), encoding="utf-8")
            self.assertEqual(read_execution_report(path, **kwargs), report)
            for key, value in (("width",9), ("factor",2), ("overlap",50),
                               ("tile_batch_size",2), ("device","cpu"),
                               ("elapsed_seconds",1)):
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
