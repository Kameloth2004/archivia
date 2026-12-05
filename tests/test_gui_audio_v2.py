"""TEST-ONLY: áudio no player Qt e controles compartilhados (sem arquivo pessoal)."""
from __future__ import annotations

import os
import unittest
from unittest.mock import patch

from support import temporary_test_directory

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

try:
    from PySide6.QtCore import QUrl
    from PySide6.QtGui import QImage
    from PySide6.QtWidgets import QApplication
    from archivia.gui_video import (
        AUDIO_EXTENSIONS, MEDIA_EXTENSIONS, VIDEO_EXTENSIONS, LocalVideoPlayer,
    )
    from archivia.gui_viewer import FilePreviewDialog
except ImportError:
    QApplication = None


@unittest.skipIf(QApplication is None, "PySide6/Qt Multimedia indisponível")
class AudioPlayerV2Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        # Os testes não dependem da preferência persistente do usuário.
        self.autoplay_guard = patch("archivia.gui_video.autoplay_enabled", return_value=False)
        self.autoplay_guard.start()
        self.addCleanup(self.autoplay_guard.stop)
        self.context = temporary_test_directory()
        self.root = self.context.__enter__()
        self.audio = self.root / "faixa.mp3"
        self.audio.write_bytes(b"TEST-ONLY NOT REAL AUDIO")
        self.video = self.root / "clipe.mp4"
        self.video.write_bytes(b"TEST-ONLY NOT REAL VIDEO")
        self.widget = LocalVideoPlayer()

    def tearDown(self):
        self.widget.release()
        self.widget.close()
        self.context.__exit__(None, None, None)

    @staticmethod
    def expected(path):
        info = path.stat()
        return info.st_size, info.st_mtime_ns

    def test_audio_formats_share_inventory_contract(self):
        self.assertIn(".mp3", AUDIO_EXTENSIONS)
        self.assertIn(".flac", AUDIO_EXTENSIONS)
        self.assertIn(".m4a", AUDIO_EXTENSIONS)
        self.assertIn(".mp4", VIDEO_EXTENSIONS)
        self.assertEqual(MEDIA_EXTENSIONS, AUDIO_EXTENSIONS | VIDEO_EXTENSIONS)

    def test_open_audio_does_not_autoplay_and_uses_audio_surface(self):
        with patch.object(self.widget.player, "play") as start:
            self.widget.open_local(self.audio)
            start.assert_not_called()
        self.assertTrue(self.widget._is_audio)
        self.assertIs(self.widget.surface.currentWidget(), self.widget.audio_surface)
        self.assertEqual(
            self.widget.player.source(), QUrl.fromLocalFile(str(self.audio)),
        )
        self.assertEqual(self.widget.track_label.text(), "faixa")

    def test_switch_audio_to_video_does_not_keep_cover(self):
        self.widget.open_local(self.audio)
        cover = QImage(90, 90, QImage.Format.Format_RGB32)
        self.widget._show_cover(cover)
        self.assertEqual(self.widget.cover_label.text(), "")
        with patch.object(self.widget.player, "play") as start:
            self.widget.open_local(self.video)
            start.assert_not_called()
        self.assertFalse(self.widget._is_audio)
        self.assertIs(self.widget.surface.currentWidget(), self.widget.video)
        self.assertEqual(self.widget.cover_label.text(), "♫")
        self.assertEqual(self.widget.track_label.text(), "")

    def test_release_resets_audio_and_source(self):
        self.widget.open_local(self.audio)
        self.widget.release()
        self.assertTrue(self.widget.player.source().isEmpty())
        self.assertFalse(self.widget._is_audio)
        self.assertFalse(self.widget.play_button.isEnabled())

    def test_controls_are_compact_and_accessible(self):
        self.assertLessEqual(self.widget.play_button.width(), 48)
        self.assertEqual(self.widget.play_button.accessibleName(), "Reproduzir")
        self.assertEqual(self.widget.pause_button.accessibleName(), "Pausar")
        self.assertEqual(self.widget.back_button.accessibleName(), "Voltar 10 segundos")
        self.assertEqual(self.widget.timeline.accessibleName(), "Posição de reprodução")

    def test_viewer_uses_same_player_for_audio(self):
        with patch.object(LocalVideoPlayer, "open_local") as open_media, \
             patch.object(LocalVideoPlayer, "release"):
            dialog = FilePreviewDialog(self.root, self.audio, self.expected(self.audio))
            try:
                open_media.assert_called_once_with(self.audio)
                self.assertIs(dialog.display.currentWidget(), dialog.video_player)
                self.assertIn("Áudio", dialog.hint_label.text())
            finally:
                dialog.reject()

    def test_viewer_switching_audio_to_video_releases_previous_source(self):
        sequence = [(self.audio, self.expected(self.audio)),
                    (self.video, self.expected(self.video))]
        with patch.object(LocalVideoPlayer, "open_local") as open_media, \
             patch.object(LocalVideoPlayer, "release") as release:
            dialog = FilePreviewDialog(
                self.root, self.audio, self.expected(self.audio), sequence=sequence,
            )
            try:
                dialog._next_file()
                self.assertEqual(open_media.call_count, 2)
                self.assertGreaterEqual(release.call_count, 1)
                self.assertEqual(dialog.file, self.video)
            finally:
                dialog.reject()


if __name__ == "__main__":
    unittest.main()
