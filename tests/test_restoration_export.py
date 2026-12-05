"""TEST-ONLY: synthetic image export."""
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
try:
    import numpy as np
    from PIL import Image, features
except ImportError:
    np = None
from archivia.restoration_export import export_restored_image


@unittest.skipIf(np is None, "Optional export dependencies absent")
class ExportTests(unittest.TestCase):
    def setUp(self):
        self.tmp = TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.source = self.root / "original.png"
        self.source.write_bytes(b"original fixture")
        self.rgb = np.full((12,16,3), (130,90,40), dtype=np.uint8)
        self.rgba = np.dstack((self.rgb, np.full((12,16),128,dtype=np.uint8)))

    def test_lossless_png_and_tiff(self):
        for fmt, ext in (("PNG","png"),("TIFF","tiff")):
            path = self.root / ("result."+ext)
            export_restored_image(self.rgba,path,source=self.source,format=fmt)
            with Image.open(path) as image:
                np.testing.assert_array_equal(np.asarray(image),self.rgba)
        self.assertEqual(self.source.read_bytes(),b"original fixture")

    def test_jpeg_and_bmp(self):
        for fmt,ext in (("JPEG","jpg"),("BMP","bmp")):
            path = self.root / ("result."+ext)
            export_restored_image(self.rgb,path,source=self.source,format=fmt)
            with Image.open(path) as image:
                self.assertEqual(image.size,(16,12))
                self.assertEqual(image.format,fmt)

    def test_webp_lossless(self):
        if not features.check("webp"):
            self.skipTest("WebP codec unavailable")
        path = self.root / "result.webp"
        export_restored_image(self.rgba,path,source=self.source,format="WEBP")
        with Image.open(path) as image:
            np.testing.assert_array_equal(np.asarray(image),self.rgba)

    def test_refuse_original_and_existing_file(self):
        with self.assertRaises(ValueError):
            export_restored_image(self.rgb,self.source,source=self.source)
        target = self.root / "existing.png"
        target.write_bytes(b"keep")
        with self.assertRaises(FileExistsError):
            export_restored_image(self.rgb,target,source=self.source)
        self.assertEqual(target.read_bytes(),b"keep")
        self.assertEqual(self.source.read_bytes(),b"original fixture")

    def test_reject_transparency_and_mismatched_extension(self):
        with self.assertRaises(ValueError):
            export_restored_image(self.rgba,self.root/"bad.jpg",source=self.source,format="JPEG")
        with self.assertRaises(ValueError):
            export_restored_image(self.rgb,self.root/"bad.jpg",source=self.source)
        self.assertFalse((self.root/"bad.jpg").exists())
        self.assertFalse(list(self.root.glob(".archivia-*")))
