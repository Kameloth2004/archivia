"""Player multimídia local para áudio e vídeo, sem autoplay nem escrita na origem.

Preserva a API pública LocalVideoPlayer para não quebrar a V2. A interface
utiliza os mesmos controles para os dois formatos; a capa do áudio é obtida
dos metadados que o backend Qt já oferece, sem varredura de arquivo adicional.
"""
from __future__ import annotations

from pathlib import Path

from PySide6.QtCore import Qt, QUrl, QSize
from PySide6.QtGui import QImage, QPixmap
from PySide6.QtMultimedia import QAudioOutput, QMediaMetaData, QMediaPlayer
from PySide6.QtMultimediaWidgets import QVideoWidget
from PySide6.QtWidgets import (
    QFrame, QHBoxLayout, QLabel, QPushButton, QSlider, QStackedWidget,
    QStyle, QVBoxLayout, QWidget,
)

from .inventory import EXTENSIONS
from .media_preferences import autoplay_enabled


VIDEO_EXTENSIONS = frozenset(EXTENSIONS["video"])
AUDIO_EXTENSIONS = frozenset(EXTENSIONS["audio"])
MEDIA_EXTENSIONS = VIDEO_EXTENSIONS | AUDIO_EXTENSIONS


def format_media_time(milliseconds: int) -> str:
    seconds = max(0, int(milliseconds) // 1000)
    hours, remaining = divmod(seconds, 3600)
    minutes, seconds = divmod(remaining, 60)
    return (
        f"{hours:02}:{minutes:02}:{seconds:02}"
        if hours else f"{minutes:02}:{seconds:02}"
    )


class LocalVideoPlayer(QWidget):
    """Player compartilhado. Nome da classe preservado por compatibilidade."""

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.setObjectName("archiviaLocalVideo")
        self.player = QMediaPlayer(self)
        self.audio = QAudioOutput(self)
        self.audio.setVolume(0.65)
        self.video = QVideoWidget(self)
        self.video.setAspectRatioMode(Qt.AspectRatioMode.KeepAspectRatio)
        self.player.setAudioOutput(self.audio)
        self.player.setVideoOutput(self.video)
        self._duration = 0
        self._seeking = False
        self._is_audio = False

        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.setSpacing(0)

        # A mídia ocupa toda a área superior; áudio mostra capa ou placeholder.
        self.surface = QStackedWidget(self)
        self.surface.setObjectName("archiviaMediaSurface")
        self.surface.addWidget(self.video)
        self.audio_surface = QFrame(self)
        self.audio_surface.setObjectName("archiviaAudioSurface")
        art_layout = QVBoxLayout(self.audio_surface)
        art_layout.setContentsMargins(24, 24, 24, 24)
        art_layout.addStretch(1)
        self.cover_label = QLabel("♫", self.audio_surface)
        self.cover_label.setObjectName("archiviaAlbumArt")
        self.cover_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.cover_label.setMinimumSize(160, 160)
        self.cover_label.setMaximumSize(350, 350)
        self.cover_label.setScaledContents(False)
        art_layout.addWidget(self.cover_label, alignment=Qt.AlignmentFlag.AlignCenter)
        self.track_label = QLabel("", self.audio_surface)
        self.track_label.setObjectName("archiviaTrackTitle")
        self.track_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.track_label.setWordWrap(True)
        art_layout.addWidget(self.track_label)
        art_layout.addStretch(1)
        self.surface.addWidget(self.audio_surface)
        outer.addWidget(self.surface, 1)

        self.control_panel = QFrame(self)
        self.control_panel.setObjectName("archiviaMediaControls")
        panel = QVBoxLayout(self.control_panel)
        panel.setContentsMargins(18, 12, 18, 10)
        panel.setSpacing(8)

        # Linha de tempo acima dos controles, sem rótulos desnecessários.
        progress = QHBoxLayout()
        progress.setSpacing(10)
        self.elapsed_label = QLabel("00:00")
        self.elapsed_label.setObjectName("archiviaMediaTime")
        self.timeline = QSlider(Qt.Orientation.Horizontal)
        self.timeline.setObjectName("archiviaMediaTimeline")
        self.timeline.setRange(0, 0)
        self.timeline.setAccessibleName("Posição de reprodução")
        self.total_label = QLabel("00:00")
        self.total_label.setObjectName("archiviaMediaTime")
        progress.addWidget(self.elapsed_label)
        progress.addWidget(self.timeline, 1)
        progress.addWidget(self.total_label)
        panel.addLayout(progress)

        controls = QHBoxLayout()
        controls.setSpacing(8)
        self.back_button = self._media_button(
            QStyle.StandardPixmap.SP_MediaSeekBackward, "Voltar 10 segundos"
        )
        self.play_button = self._media_button(
            QStyle.StandardPixmap.SP_MediaPlay, "Reproduzir"
        )
        self.play_button.setObjectName("archiviaPrimaryPlay")
        self.pause_button = self._media_button(
            QStyle.StandardPixmap.SP_MediaPause, "Pausar"
        )
        self.stop_button = self._media_button(
            QStyle.StandardPixmap.SP_MediaStop, "Parar"
        )
        self.forward_button = self._media_button(
            QStyle.StandardPixmap.SP_MediaSeekForward, "Avançar 10 segundos"
        )
        controls.addStretch(1)
        for button in (
            self.back_button, self.play_button, self.pause_button,
            self.stop_button, self.forward_button,
        ):
            controls.addWidget(button)
        controls.addStretch(1)
        self.mute_button = self._media_button(
            QStyle.StandardPixmap.SP_MediaVolume, "Silenciar"
        )
        controls.addWidget(self.mute_button)
        self.volume_slider = QSlider(Qt.Orientation.Horizontal)
        self.volume_slider.setObjectName("archiviaVolumeSlider")
        self.volume_slider.setAccessibleName("Volume")
        self.volume_slider.setRange(0, 100)
        self.volume_slider.setValue(65)
        self.volume_slider.setFixedWidth(110)
        controls.addWidget(self.volume_slider)
        panel.addLayout(controls)

        self.status_label = QLabel("Selecione um arquivo para reproduzir.")
        self.status_label.setObjectName("archiviaMediaStatus")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.status_label.setWordWrap(True)
        panel.addWidget(self.status_label)
        outer.addWidget(self.control_panel)

        self.play_button.clicked.connect(self.player.play)
        self.pause_button.clicked.connect(self.player.pause)
        self.stop_button.clicked.connect(self.player.stop)
        self.back_button.clicked.connect(lambda: self.seek_relative(-10_000))
        self.forward_button.clicked.connect(lambda: self.seek_relative(10_000))
        self.timeline.sliderPressed.connect(self._start_seek)
        self.timeline.sliderReleased.connect(self._finish_seek)
        self.player.positionChanged.connect(self._position_changed)
        self.player.durationChanged.connect(self._duration_changed)
        self.volume_slider.valueChanged.connect(
            lambda value: self.audio.setVolume(value / 100.0)
        )
        self.mute_button.clicked.connect(self._toggle_mute)
        self.player.errorOccurred.connect(self._error)
        self.player.playbackStateChanged.connect(self._playback_state)
        self.player.metaDataChanged.connect(self._update_audio_metadata)

        self.setStyleSheet("""
            QFrame#archiviaMediaControls {
                background: #f2f7fc;
                border-top: 1px solid #cad9e8;
                border-bottom-left-radius: 10px;
                border-bottom-right-radius: 10px;
            }
            QFrame#archiviaAudioSurface { background: #151e2c; }
            QLabel#archiviaAlbumArt {
                background: #28364c;
                border: 1px solid #526b85;
                border-radius: 13px;
                color: #d2e9fa;
                font-size: 86px;
                font-weight: 600;
            }
            QLabel#archiviaTrackTitle {
                color: #edf5ff; font-size: 17px; font-weight: 600;
                padding-top: 10px;
            }
            QPushButton#archiviaMediaButton {
                background: #e4edf7;
                border: 1px solid #b7cfe2;
                border-radius: 17px;
                min-width: 34px; min-height: 34px;
            }
            QPushButton#archiviaMediaButton:hover { background: #cbe2f8; }
            QPushButton#archiviaMediaButton:pressed { background: #a6cfee; }
            QPushButton#archiviaMediaButton:disabled { background: #e9edf1; }
            QPushButton#archiviaPrimaryPlay {
                background: #178ac8;
                border: 1px solid #1171ad;
                border-radius: 21px;
                min-width: 42px; min-height: 42px;
            }
            QPushButton#archiviaPrimaryPlay:hover { background: #0f76b3; }
            QPushButton#archiviaPrimaryPlay:pressed { background: #0b6090; }
            QPushButton#archiviaPrimaryPlay:disabled { background: #9ab7ca; }
            QLabel#archiviaMediaTime {
                color: #334e68;
                font-family: Consolas, monospace;
                font-size: 12px;
            }
            QLabel#archiviaMediaStatus { color: #637b91; font-size: 11px; }
            QSlider#archiviaMediaTimeline::groove:horizontal,
            QSlider#archiviaVolumeSlider::groove:horizontal {
                height: 5px; background: #c2d7e8; border-radius: 2px;
            }
            QSlider#archiviaMediaTimeline::handle:horizontal,
            QSlider#archiviaVolumeSlider::handle:horizontal {
                width: 14px; height: 14px; margin: -5px 0;
                background: #1687c4; border-radius: 7px;
            }
            QSlider#archiviaMediaTimeline::sub-page:horizontal,
            QSlider#archiviaVolumeSlider::sub-page:horizontal {
                background: #1687c4; border-radius: 2px;
            }
        """)
        self._set_controls(False)

    def _media_button(self, standard_icon: QStyle.StandardPixmap, label: str) -> QPushButton:
        button = QPushButton(self)
        button.setObjectName("archiviaMediaButton")
        button.setIcon(self.style().standardIcon(standard_icon))
        button.setIconSize(QSize(20, 20))
        button.setToolTip(label)
        button.setAccessibleName(label)
        button.setFixedSize(38, 38)
        return button

    def _set_controls(self, available: bool) -> None:
        for control in (
            self.play_button, self.pause_button, self.stop_button,
            self.back_button, self.forward_button, self.timeline,
        ):
            control.setEnabled(available)

    def _reset_cover(self, name: str) -> None:
        self.cover_label.clear()
        self.cover_label.setText("♫")
        self.cover_label.setToolTip("Sem capa incorporada disponível")
        self.track_label.setText(name)

    def _show_cover(self, artwork: QImage) -> None:
        """Mostra somente imagem recebida via metadados Qt, sem escrever no disco."""
        if artwork.isNull() or artwork.width() * artwork.height() > 32_000_000:
            return
        image = artwork.scaled(
            320, 320, Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation,
        )
        self.cover_label.setText("")
        self.cover_label.setPixmap(QPixmap.fromImage(image))
        self.cover_label.setToolTip("Capa incorporada nos metadados")

    def _update_audio_metadata(self) -> None:
        if not self._is_audio:
            return
        try:
            metadata = self.player.metaData()
            cover = metadata.value(QMediaMetaData.Key.CoverArtImage)
            if isinstance(cover, QImage):
                self._show_cover(cover)
            elif isinstance(cover, QPixmap):
                self._show_cover(cover.toImage())
            title = metadata.value(QMediaMetaData.Key.Title)
            if isinstance(title, str) and title.strip():
                self.track_label.setText(title.strip()[:180])
        except (RuntimeError, TypeError, AttributeError):
            # O fallback visual permanece se o backend não expuser a capa.
            return

    def open_local(self, path: Path) -> None:
        """Abre áudio ou vídeo local, sem chamar play()."""
        self.release()
        self._is_audio = path.suffix.lower() in AUDIO_EXTENSIONS
        if self._is_audio:
            self._reset_cover(path.stem)
            self.surface.setCurrentWidget(self.audio_surface)
        else:
            self.surface.setCurrentWidget(self.video)
        self._set_controls(True)
        kind = "Áudio" if self._is_audio else "Vídeo"
        self.status_label.setText(f"{kind} pronto. Clique em Reproduzir.")
        self.player.setSource(QUrl.fromLocalFile(str(path)))
        # Preferência global, aplicada somente no player aberto pelo usuário.
        # A geração de miniaturas utiliza serviço independente e não a consulta.
        if autoplay_enabled():
            self.player.play()

    def release(self) -> None:
        """Para a reprodução e solta o handle do arquivo ao navegar/fechar."""
        self.player.stop()
        self.player.setSource(QUrl())
        self._duration = 0
        self._seeking = False
        self._is_audio = False
        self.timeline.setRange(0, 0)
        self.timeline.setValue(0)
        self.elapsed_label.setText("00:00")
        self.total_label.setText("00:00")
        self._reset_cover("")
        self._set_controls(False)

    def seek_relative(self, delta_ms: int) -> None:
        if not self.player.isSeekable():
            return
        self.player.setPosition(max(
            0, min(self.player.position() + delta_ms, self._duration),
        ))

    def _start_seek(self) -> None:
        self._seeking = True

    def _finish_seek(self) -> None:
        self._seeking = False
        if self.player.isSeekable():
            self.player.setPosition(self.timeline.value())

    def _duration_changed(self, duration: int) -> None:
        self._duration = max(0, duration)
        self.timeline.setRange(0, self._duration)
        self.total_label.setText(format_media_time(self._duration))

    def _position_changed(self, position: int) -> None:
        self.elapsed_label.setText(format_media_time(position))
        if not self._seeking:
            self.timeline.setValue(max(0, position))

    def _toggle_mute(self) -> None:
        muted = not self.audio.isMuted()
        self.audio.setMuted(muted)
        icon = (
            QStyle.StandardPixmap.SP_MediaVolumeMuted
            if muted else QStyle.StandardPixmap.SP_MediaVolume
        )
        self.mute_button.setIcon(self.style().standardIcon(icon))
        self.mute_button.setToolTip("Restaurar áudio" if muted else "Silenciar")
        self.mute_button.setAccessibleName(self.mute_button.toolTip())

    def _playback_state(self, state) -> None:
        if state == QMediaPlayer.PlaybackState.PlayingState:
            self.status_label.setText("Reproduzindo.")
        elif state == QMediaPlayer.PlaybackState.PausedState:
            self.status_label.setText("Pausado.")

    def _error(self, _error, message: str) -> None:
        self.status_label.setText(
            "Não foi possível reproduzir esta mídia. "
            f"Verifique codec/backend multimídia: {message[:180]}"
        )
