# src/archivia/gui_video.py

- format_media_time · function · L29-L36 — def format_media_time(milliseconds: int) -> str
- LocalVideoPlayer · class · L39-L359 — class LocalVideoPlayer(QWidget)
- __init__ · method · L42-L227 — def __init__(self, parent=None) -> None
- _media_button · method · L229-L237 — def _media_button(self, standard_icon: QStyle.StandardPixmap, label: str) -> QPushButton
- _set_controls · method · L239-L244 — def _set_controls(self, available: bool) -> None
- _reset_cover · method · L246-L250 — def _reset_cover(self, name: str) -> None
- _show_cover · method · L252-L262 — def _show_cover(self, artwork: QImage) -> None
- _update_audio_metadata · method · L264-L279 — def _update_audio_metadata(self) -> None
- open_local · method · L281-L297 — def open_local(self, path: Path) -> None
- release · method · L299-L311 — def release(self) -> None
- seek_relative · method · L313-L318 — def seek_relative(self, delta_ms: int) -> None
- _start_seek · method · L320-L321 — def _start_seek(self) -> None
- _finish_seek · method · L323-L326 — def _finish_seek(self) -> None
- _duration_changed · method · L328-L331 — def _duration_changed(self, duration: int) -> None
- _position_changed · method · L333-L336 — def _position_changed(self, position: int) -> None
- _toggle_mute · method · L338-L347 — def _toggle_mute(self) -> None
- _playback_state · method · L349-L353 — def _playback_state(self, state) -> None
- _error · method · L355-L359 — def _error(self, _error, message: str) -> None
