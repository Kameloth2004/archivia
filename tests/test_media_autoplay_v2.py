"""TEST-ONLY: preferência persistente de autoplay sem arquivos pessoais."""
from __future__ import annotations

import os
import unittest
from unittest.mock import patch

from support import temporary_test_directory

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

try:
    from PySide6.QtCore import QSettings, QUrl
    from PySide6.QtWidgets import QApplication
    from archivia.media_preferences import (
        AUTOPLAY_KEY, autoplay_enabled, set_autoplay_enabled,
    )
    from archivia.gui_video import LocalVideoPlayer
except ImportError:
    QApplication = None


@unittest.skipIf(QApplication is None, "PySide6/Qt Multimedia indisponível")
class MediaAutoplayPreferenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        self.context = temporary_test_directory()
        self.root = self.context.__enter__()
        self.settings = QSettings(
            str(self.root / "preferencias_teste.ini"), QSettings.Format.IniFormat,
        )
        self.widget = LocalVideoPlayer()
        self.audio = self.root / "teste.mp3"
        self.video = self.root / "teste.mp4"
        self.audio.write_bytes(b"TEST ONLY")
        self.video.write_bytes(b"TEST ONLY")

    def tearDown(self):
        self.widget.release()
        self.widget.close()
        self.settings.clear()
        self.settings.sync()
        self.context.__exit__(None, None, None)

    def test_absent_setting_defaults_to_manual(self):
        self.assertFalse(autoplay_enabled(self.settings))

    def test_enabled_and_disabled_are_persistent(self):
        set_autoplay_enabled(True, self.settings)
        self.assertTrue(autoplay_enabled(self.settings))
        reloaded = QSettings(
            str(self.root / "preferencias_teste.ini"), QSettings.Format.IniFormat,
        )
        self.assertTrue(autoplay_enabled(reloaded))
        set_autoplay_enabled(False, self.settings)
        self.assertFalse(autoplay_enabled(reloaded))

    def test_invalid_values_do_not_enable_autoplay(self):
        for invalid in ("maybe", "enabled by accident", "2", {}, []):
            self.settings.setValue(AUTOPLAY_KEY, invalid)
            self.assertFalse(autoplay_enabled(self.settings))

    def test_manual_mode_does_not_start_on_open(self):
        with patch("archivia.gui_video.autoplay_enabled", return_value=False) , \
             patch.object(self.widget.player, "play") as play:
            self.widget.open_local(self.audio)
            play.assert_not_called()
        self.assertEqual(self.widget.player.source(), QUrl.fromLocalFile(str(self.audio)))

    def test_enabled_mode_starts_audio_on_open(self):
        with patch("archivia.gui_video.autoplay_enabled", return_value=True) , \
             patch.object(self.widget.player, "play") as play:
            self.widget.open_local(self.audio)
            play.assert_called_once_with()

    def test_enabled_mode_starts_video_on_open(self):
        with patch("archivia.gui_video.autoplay_enabled", return_value=True) , \
             patch.object(self.widget.player, "play") as play:
            self.widget.open_local(self.video)
            play.assert_called_once_with()
        self.assertFalse(self.widget._is_audio)

    def test_release_does_not_autoplay(self):
        with patch("archivia.gui_video.autoplay_enabled", return_value=True) , \
             patch.object(self.widget.player, "play") as play:
            self.widget.open_local(self.audio)
            self.widget.release()
            play.assert_called_once()
        self.assertTrue(self.widget.player.source().isEmpty())


if __name__ == "__main__":
    unittest.main()
