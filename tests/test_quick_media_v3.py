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

    def test_visible_video_cards_request_and_receive_frames_without_selection(self):
        code = """
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from PySide6.QtCore import QObject, QEventLoop, QTimer, QUrl, QSize, Signal
from PySide6.QtGui import QGuiApplication, QImage
from PySide6.QtQuick import QQuickItem
from shiboken6 import getCppPointer, wrapInstance
from archivia.quick import create_engine

app = QGuiApplication([])
class FakeService(QObject):
    ready = Signal(str, object, object, int, object)
    def __init__(self, parent):
        super().__init__(parent)
        self.calls = []
        self.generation = 0
    def reset(self, generation):
        self.generation = generation
    def is_idle(self):
        return True
    def request(self, path, size, modified, generation):
        self.calls.append((path, size, modified, generation))
        frame = QImage(80, 60, QImage.Format.Format_RGB32)
        frame.fill(0xff335577)
        self.ready.emit(path, size, modified, generation, frame)

def wait_until(predicate, label):
    for _ in range(100):
        if predicate():
            return
        loop = QEventLoop()
        QTimer.singleShot(50, loop.quit)
        loop.exec()
    assert predicate(), "Timed out: " + label

def as_quick_item(obj):
    if isinstance(obj, QQuickItem):
        return obj
    assert obj is not None
    return wrapInstance(getCppPointer(obj)[0], QQuickItem)

def preview_items(item):
    # GridView delegates are visually parented to contentItem, not necessarily
    # QObject children of the window. Inspect actual rendered delegate items.
    if item.objectName() == 'fileArtworkPreview':
        yield item
    for child in item.childItems():
        yield from preview_items(child)

def ready_sources(grid):
    sources = set()
    for item in preview_items(as_quick_item(grid.property('contentItem'))):
        status = item.property('status')
        # QML Image.Ready == 1; bindings may expose an enum or integer.
        if getattr(status, 'value', status) == 1:
            sources.add(item.property('source').toString())
    return sources

with TemporaryDirectory() as directory:
    folder = Path(directory)
    (folder / 'first.mp4').write_bytes(b'first fixture')
    (folder / 'second.mkv').write_bytes(b'second fixture')
    with patch('archivia.video_thumbnails.VideoThumbnailService', FakeService):
        engine = create_engine(database=folder / 'catalog.sqlite3')
        root = engine.rootObjects()[0]
        controller = engine.rootContext().contextProperty('catalogController')
        controller.openFolder(QUrl.fromLocalFile(str(folder)))
        wait_until(lambda: not controller.busy, 'folder scan')
        refs = [row['ref'] for row in controller.files]
        assert len(refs) == 2
        assert root.property('selectedName') == ''
        wait_until(lambda: all(controller._thumbnails.has_video(ref) for ref in refs), 'video cache')
        assert len(controller._video.calls) == 2
        grid = as_quick_item(root.findChild(QObject, 'fileGrid'))
        expected = {'image://quickthumb/' + ref for ref in refs}
        wait_until(lambda: expected.issubset(ready_sources(grid)), 'visible delegate images ready')
        root.setProperty('selectedName', 'first.mp4')
        app.processEvents()
        assert len(controller._video.calls) == 2
        assert controller._video_generation == controller._video.generation
        for ref in refs:
            assert not controller._thumbnails.requestImage(ref, QSize(), QSize(64, 64)).isNull()
        generation = controller._video_generation
        controller.showDemo()
        assert controller._video_generation > generation
        assert all(not controller._thumbnails.has_video(ref) for ref in refs)
        assert not controller._video_pending
        root.close()
        del engine
"""
        result = subprocess.run(
            [sys.executable, "-c", code],
            env={**os.environ, "QT_QPA_PLATFORM": "offscreen", "QT_QUICK_BACKEND": "software"},
            capture_output=True, encoding="utf-8", errors="backslashreplace", timeout=60,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn("ReferenceError", result.stderr)
        self.assertNotIn("TypeError", result.stderr)

    def test_embedded_audio_cover_and_fallback(self):
        code = """
from pathlib import Path
from tempfile import TemporaryDirectory
import wave
from PySide6.QtCore import QSize
from PySide6.QtGui import QGuiApplication, QImage
from mutagen.wave import WAVE
from mutagen.id3 import APIC
from archivia.quick_catalog import read_folder
from archivia.quick_thumbnails import QuickThumbnails

app = QGuiApplication([])
with TemporaryDirectory() as directory:
    root = Path(directory)
    cover = root / 'cover.png'
    image = QImage(40, 30, QImage.Format.Format_RGB32)
    image.fill(0xffde3412)
    assert image.save(str(cover))
    for name in ('tagged.wav', 'plain.wav'):
        with wave.open(str(root / name), 'wb') as audio:
            audio.setparams((1, 2, 8000, 8000, 'NONE', 'not compressed'))
            audio.writeframes(b'\\x00' * 16000)
    audio = WAVE(root / 'tagged.wav')
    audio.add_tags()
    audio.tags.add(APIC(mime='image/png', type=3, desc='Cover', data=cover.read_bytes()))
    audio.save()
    original = (root / 'tagged.wav').read_bytes()
    rows, errors, items = read_folder(root)
    assert not errors
    provider = QuickThumbnails()
    provider.replace(items)
    for name in ('tagged.wav', 'plain.wav'):
        row = next(r for r in rows if r['name'] == name)
        assert row['thumbnail']
        preview = provider.requestImage(row['ref'], QSize(), QSize(64, 64))
        assert not preview.isNull()
        assert (preview.pixelColor(preview.width() // 2, preview.height() // 2).name() == '#de3412') == (name == 'tagged.wav')
    assert (root / 'tagged.wav').read_bytes() == original
"""
        result = subprocess.run(
            [sys.executable, "-c", code],
            env={**os.environ, "QT_QPA_PLATFORM": "offscreen", "QT_QUICK_BACKEND": "software"},
            capture_output=True, encoding="utf-8", errors="backslashreplace", timeout=60,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
