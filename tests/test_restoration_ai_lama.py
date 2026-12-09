"""CPU regression tests for Big-LaMa integration; no downloads or real weights."""
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path
from threading import Event
from unittest.mock import patch
from types import SimpleNamespace

from archivia.restoration_ai import AiJobRequest, ImageData, JobCancelled
from archivia.restoration_ai_lama_provider import LamaProvider, validate_report
from archivia.restoration_ai_lama_runner import infer, verify_weights
from archivia.restoration_ai_lama_masks import prepare_mask, context_bounds, compose_inpainting

try:
    import numpy as np
    import cv2
    from PIL import Image
except ImportError:
    np = None

try:
    import torch
except ImportError:
    torch = None


class Contracts(unittest.TestCase):
    def test_checksum(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)/"big-lama.pt"
            p.write_bytes(b"fixture")
            with self.assertRaises(ValueError):
                verify_weights(p)
            with patch("archivia.restoration_ai_lama_runner.MODEL_SHA256",
                       hashlib.sha256(b"fixture").hexdigest()):
                verify_weights(p)

    def test_report(self):
        valid = dict(schema=1,ok=True,model="lama",factor=1,width=9,height=7,
                     masked_pixels=3,device="cpu",load_seconds=1,
                     inference_seconds=2,elapsed_seconds=3,peak_vram_bytes=0)
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)/"report.json"
            p.write_text(json.dumps(valid))
            self.assertEqual(validate_report(p,9,7,3,"cpu"),valid)
            for key,value in (("ok",1),("width",8),("masked_pixels",4),
                              ("device","cuda"),("load_seconds",-1),
                              ("inference_seconds",float("nan")),("elapsed_seconds",1),
                              ("peak_vram_bytes",True)):
                with self.subTest(key=key):
                    p.write_text(json.dumps(dict(valid,**{key:value})))
                    with self.assertRaises(ValueError):
                        validate_report(p,9,7,3,"cpu")

    def test_mask_contract(self):
        img=ImageData(2,2,3,bytes(12))
        for mask in (None,b"\x00"*4,b"\xff",bytes([0,1,0,255])):
            with self.subTest(mask=mask),self.assertRaises(ValueError):
                AiJobRequest("lama","photo_inpainting",img,mask=mask).validate()
        AiJobRequest("lama","photo_inpainting",img,mask=bytes([0,255,0,0])).validate()


@unittest.skipIf(np is None,"Optional restoration dependencies unavailable")
class Masks(unittest.TestCase):
    def setUp(self):
        self.source=np.full((17,21,4),40,dtype=np.uint8)
        self.source[:,:,3]=255
        self.source[8,9,3]=0
        self.damage=np.zeros((17,21),dtype=bool)
        self.damage[8,8]=True
        self.protection=np.zeros_like(self.damage)
        self.protection[8,7]=True

    def test_expansion_protection_alpha(self):
        m=prepare_mask(self.source,self.damage,self.protection,expansion=2)
        self.assertTrue(m[8,8])
        self.assertTrue(m[7,8])
        self.assertFalse(m[8,7])
        self.assertFalse(m[8,9])
        self.assertEqual(int(self.damage.sum()),1)

    def test_reject_empty_and_full(self):
        for mask in (np.zeros_like(self.damage), self.damage.astype(np.uint8)):
            with self.assertRaises(ValueError):
                prepare_mask(self.source,mask)
        with self.assertRaises(ValueError):
            prepare_mask(self.source,self.damage,self.damage)
        with self.assertRaises(ValueError):
            prepare_mask(self.source[:,:,:3],np.ones_like(self.damage))

    def test_context(self):
        m=np.zeros((500,600),dtype=bool)
        m[100:110,200:220]=True
        self.assertEqual(context_bounds(m,64),(36,174,136,284))
        self.assertEqual(context_bounds(m,None),(0,500,0,600))
        m[:2,:2]=True
        self.assertEqual(context_bounds(m,64),(0,174,0,284))
        with self.assertRaises(ValueError):
            context_bounds(m,0)

    def test_intensity_feather_external_and_alpha(self):
        m=prepare_mask(self.source,self.damage,self.protection,expansion=4)
        neural=np.full_like(self.source,200)
        for intensity in (0,50,100):
            for feather in (0,3):
                with self.subTest(intensity=intensity,feather=feather):
                    out=compose_inpainting(self.source,neural,m,intensity=intensity,feather=feather)
                    np.testing.assert_array_equal(out[~m],self.source[~m])
                    np.testing.assert_array_equal(out[:,:,3],self.source[:,:,3])
                    if intensity==0:
                        np.testing.assert_array_equal(out,self.source)
                    elif feather==0:
                        self.assertTrue((out[m,:3]==40+160*intensity//100).all())
                    else:
                        self.assertTrue((out[m,:3]<=40+160*intensity//100).all())
                        self.assertTrue((out[m,:3]<40+160*intensity//100).any())
        self.assertTrue((neural==200).all())


@unittest.skipIf(np is None,"Optional restoration dependencies unavailable")
class ProviderTests(unittest.TestCase):
    def test_subprocess_composition_and_cancellation(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder=Path(tmp)
            (folder/"big-lama.pt").write_bytes(b"fixture")
            pref=SimpleNamespace(enabled=True,python_executable=sys.executable,device="cpu")
            provider=LamaProvider(pref,margin=64)
            source=np.full((180,200,4),45,dtype=np.uint8)
            source[:,:,3]=190
            source[90,91,3]=0
            mask=np.zeros(source.shape[:2],dtype=np.uint8)
            mask[90:92,90:92]=255
            request=AiJobRequest("lama","photo_inpainting",
                ImageData(200,180,4,source.tobytes()),mask=mask.tobytes())
            def fake_popen(command,**kwargs):
                options=dict(zip(command[2::2],command[3::2]))
                with Image.open(options["--input"]) as im:
                    w,h=im.size
                with Image.open(options["--mask"]) as im:
                    count=int((np.asarray(im)==255).sum())
                Image.new("RGB",(w,h),(222,222,222)).save(options["--output"])
                Path(options["--report"]).write_text(json.dumps(dict(
                    schema=1,ok=True,model="lama",factor=1,width=w,height=h,
                    masked_pixels=count,device="cpu",load_seconds=1,
                    inference_seconds=1,elapsed_seconds=2,peak_vram_bytes=0)))
                Path(options["--stages"]).write_text("imports\nload\ninfer\nsave\nexit\n")
                return SimpleNamespace(poll=lambda:0,returncode=0)
            with patch("archivia.restoration_ai_lama_provider.subprocess.Popen",side_effect=fake_popen):
                result=provider.run(request,folder,Event(),lambda *_:None)
            out=np.frombuffer(result.image.pixels,dtype=np.uint8).reshape(source.shape)
            allowed=(mask==255)&(source[:,:,3]>0)
            np.testing.assert_array_equal(out[~allowed],source[~allowed])
            np.testing.assert_array_equal(out[:,:,3],source[:,:,3])
            self.assertTrue((out[allowed,:3]==222).all())
            self.assertEqual(result.metadata["crop_width"],130)
            self.assertEqual(result.metadata["masked_pixels"],3)
            cancel=Event()
            cancel.set()
            with self.assertRaises(JobCancelled):
                provider.run(request,folder,cancel,lambda *_:None)


@unittest.skipIf(np is None or torch is None,"Optional torch/array dependencies unavailable")
class InferenceTests(unittest.TestCase):
    def test_padding_and_composition(self):
        def fake(image,mask):
            self.assertEqual(tuple(image.shape),(1,3,16,16))
            self.assertEqual(tuple(mask.shape),(1,1,16,16))
            return torch.ones_like(image)
        image=np.full((9,13,3),40,dtype=np.uint8)
        mask=np.zeros((9,13),dtype=bool)
        mask[0,0]=True
        output=infer(fake,image,mask,"cpu")
        np.testing.assert_array_equal(output[~mask],image[~mask])
        self.assertTrue((output[mask]==255).all())

    def test_bad_neural_output(self):
        image=np.zeros((8,8,3),dtype=np.uint8)
        mask=np.eye(8,dtype=bool)
        for fake in (lambda x,m:x[:,:,:1,:],
                     lambda x,m:torch.full_like(x,float("nan"))):
            with self.assertRaises(ValueError):
                infer(fake,image,mask,"cpu")
