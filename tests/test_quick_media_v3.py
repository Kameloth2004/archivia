"""TEST-ONLY: verify provider integration without requiring a real video codec."""
import os
import subprocess
import sys
import unittest


class QuickMediaTests(unittest.TestCase):
    def test_audio_video_provider_and_identity(self):
        code = """
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from PySide6.QtCore import QSize
from PySide6.QtGui import QGuiApplication, QImage
from archivia.file_identity import file_identity
from archivia.quick_thumbnails import QuickThumbnails

app = QGuiApplication([])
with TemporaryDirectory() as directory:
    root = Path(directory)
    audio = root / 'test.mp3'
    video = root / 'test.mp4'
    audio.write_bytes(b'synthetic audio')
    video.write_bytes(b'synthetic video')
    a = (root, audio, file_identity(audio.stat()))
    v = (root, video, file_identity(video.stat()))
    provider = QuickThumbnails()
    provider.replace({'a': a, 'v': v})
    frame = QImage(24, 16, QImage.Format.Format_RGB32)
    frame.fill(0xff445566)
    with patch('archivia.quick_thumbnails.generate_audio_thumbnail', return_value=frame) as decoder:
        assert not provider.requestImage('a', QSize(), QSize(64, 64)).isNull()
        decoder.assert_called_once_with(str(audio), 64)
    assert provider.requestImage('v', QSize(), QSize(64, 64)).isNull()
    assert provider.publish_video('v', v, frame)
    assert not provider.requestImage('v', QSize(), QSize(64, 64)).isNull()
    video.write_bytes(b'changed file, different size')
    assert provider.requestImage('v', QSize(), QSize(64, 64)).isNull()
    assert not provider.publish_video('v', v, frame)
    provider.replace({})
    assert provider.requestImage('a', QSize(), QSize(64, 64)).isNull()
"""
        result = subprocess.run(
            [sys.executable, "-c", code],
            env={**os.environ, "QT_QPA_PLATFORM": "offscreen", "QT_QUICK_BACKEND": "software"},
            # Native Qt diagnostics may use a Windows code page even in UTF-8 mode.
            # Preserve undecodable bytes as escapes instead of losing the entire pipe.
            capture_output=True, encoding="utf-8", errors="backslashreplace", timeout=45,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
