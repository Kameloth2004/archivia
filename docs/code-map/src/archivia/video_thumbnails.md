# src/archivia/video_thumbnails.py

- VideoThumbnailService · class · L28-L191 — class VideoThumbnailService(QObject)
- __init__ · method · L33-L54 — def __init__(self, parent: QObject | None = None) -> None
- is_idle · method · L56-L58 — def is_idle(self) -> bool
- reset · method · L60-L70 — def reset(self, generation: int) -> None
- request · method · L72-L89 — def request(self, path: str, size: int, modified_ns: int, generation: int) -> None
- _start_next · method · L91-L115 — def _start_next(self) -> None
- _media_status · method · L117-L130 — def _media_status(self, status: QMediaPlayer.MediaStatus) -> None
- _on_media_error · method · L132-L133 — def _on_media_error(self, *_args: object) -> None
- _frame_ready · method · L135-L169 — def _frame_ready(self, frame: object) -> None
- _finish · method · L171-L186 — def _finish(self) -> None
- close · method · L188-L191 — def close(self) -> None
