"""TEST-ONLY: capas embutidas, fallback musical e isolamento do Explorador."""
from __future__ import annotations

import os
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from support import temporary_test_directory

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

try:
    from PySide6.QtCore import QBuffer, QByteArray, QIODevice, Qt
    from PySide6.QtGui import QImage
    from PySide6.QtWidgets import QApplication
    from archivia.audio_artwork import (
        MAX_ARTWORK_BYTES, _embedded_pictures, decode_embedded_artwork,
        read_audio_artwork,
    )
    from archivia.audio_thumbnails import audio_placeholder, generate_audio_thumbnail
    from archivia.gui_explorer import (
        _AudioThumbnailTask, _ThumbnailEvents, ExplorerPanel,
    )
except ImportError:
    QApplication = None


@unittest.skipIf(QApplication is None, "Qt/PySide6 indisponível")
class AudioThumbnailV2Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        self.context = temporary_test_directory()
        self.root = self.context.__enter__()
        self.audio = self.root / "teste.mp3"
        self.audio.write_bytes(b"TEST-ONLY")

    def tearDown(self):
        self.context.__exit__(None, None, None)

    @staticmethod
    def png_bytes() -> bytes:
        image = QImage(64, 32, QImage.Format.Format_RGB32)
        image.fill(Qt.GlobalColor.cyan)
        output = QByteArray()
        buffer = QBuffer(output)
        if not buffer.open(QIODevice.OpenModeFlag.WriteOnly):
            raise RuntimeError("Fixture QBuffer indisponível")
        if not image.save(buffer, "PNG"):
            raise RuntimeError("Fixture PNG indisponível")
        buffer.close()
        return bytes(output)

    def test_cover_png_decodes_and_is_reduced(self):
        image = decode_embedded_artwork(self.png_bytes(), max_side=24)
        self.assertFalse(image.isNull())
        self.assertLessEqual(max(image.width(), image.height()), 24)

    def test_large_or_invalid_cover_falls_back_safely(self):
        self.assertTrue(decode_embedded_artwork(b"invalid image").isNull())
        self.assertTrue(decode_embedded_artwork(
            b"x" * (MAX_ARTWORK_BYTES + 1),
        ).isNull())
        self.assertFalse(audio_placeholder().isNull())

    def test_front_cover_takes_precedence_in_id3(self):
        back = SimpleNamespace(FrameID="APIC", type=4, data=b"back")
        front = SimpleNamespace(FrameID="APIC", type=3, data=b"front")
        tags = {"APIC:back": back, "APIC:front": front}
        media = SimpleNamespace(tags=tags, pictures=[])
        self.assertEqual(_embedded_pictures(media)[0][1], b"front")

    def test_flac_and_mp4_cover_types(self):
        cover = self.png_bytes()
        flac = SimpleNamespace(
            pictures=[SimpleNamespace(type=3, data=cover)], tags={},
        )
        mp4 = SimpleNamespace(pictures=[], tags={"covr": [cover]})
        self.assertEqual(_embedded_pictures(flac)[0][1], cover)
        self.assertEqual(_embedded_pictures(mp4)[0][1], cover)

    def test_read_mp3_embedded_front_cover_when_mutagen_available(self):
        try:
            import mutagen
        except ImportError:
            self.skipTest("Mutagen opcional não instalado")
        cover = self.png_bytes()
        fake_tag = SimpleNamespace(FrameID="APIC", type=3, data=cover)
        media = SimpleNamespace(tags={"APIC:cover": fake_tag}, pictures=[])
        with patch("mutagen.File", return_value=media):
            image = read_audio_artwork(self.audio, max_side=32)
        self.assertFalse(image.isNull())
        self.assertLessEqual(max(image.width(), image.height()), 32)

    def test_missing_artwork_uses_music_symbol(self):
        with patch("archivia.audio_thumbnails.read_audio_artwork",
                   return_value=QImage()):
            image = generate_audio_thumbnail(str(self.audio))
        self.assertFalse(image.isNull())
        self.assertEqual((image.width(), image.height()), (128, 128))

    def test_unchanged_audio_task_emits_image(self):
        events = _ThumbnailEvents()
        results = []
        events.ready.connect(lambda *values: results.append(values))
        stat_info = self.audio.stat()
        with patch("archivia.gui_explorer.generate_audio_thumbnail",
                   return_value=audio_placeholder()):
            task = _AudioThumbnailTask(
                self.root, str(self.audio), stat_info.st_size,
                stat_info.st_mtime_ns, 4, events,
            )
            task.run()
        self.app.processEvents()
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0][3], 4)
        self.assertFalse(results[0][4].isNull())

    def test_modified_audio_is_not_published(self):
        events = _ThumbnailEvents()
        results = []
        events.ready.connect(lambda *values: results.append(values))
        st = self.audio.stat()
        self.audio.write_bytes(b"CHANGED TEST DATA")
        with patch("archivia.gui_explorer.generate_audio_thumbnail") as decoder:
            _AudioThumbnailTask(
                self.root, str(self.audio), st.st_size, st.st_mtime_ns, 1, events,
            ).run()
            decoder.assert_not_called()
        self.app.processEvents()
        self.assertEqual(results, [])

    def test_old_generation_does_not_replace_audio_icon(self):
        panel = ExplorerPanel()
        try:
            panel.set_active_folder(self.root)
            item = next(
                panel.files.item(i) for i in range(panel.files.count())
                if panel.files.item(i).text() == "teste.mp3"
            )
            icon_key = item.icon().cacheKey()
            st = self.audio.stat()
            panel._apply_thumbnail(
                str(self.audio), st.st_size, st.st_mtime_ns,
                panel._generation - 1, audio_placeholder(),
            )
            self.assertEqual(item.icon().cacheKey(), icon_key)
        finally:
            panel.set_active_folder(None)
            panel.close()
            self.assertTrue(panel._pool.waitForDone(10000))

    def test_mutagen_optional_fallback_does_not_crash(self):
        # A leitura de arquivo inválido (ou sem capa) nunca altera a origem.
        before = self.audio.read_bytes()
        image = read_audio_artwork(self.audio)
        self.assertTrue(image.isNull())
        self.assertEqual(self.audio.read_bytes(), before)


if __name__ == "__main__":
    unittest.main()
