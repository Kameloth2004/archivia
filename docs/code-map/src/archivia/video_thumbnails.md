# src/archivia/video_thumbnails.py

- VideoThumbnailService · class · L28-L187 — class VideoThumbnailService(QObject)
- __init__ · method · L33-L54 — def __init__(self, parent: QObject | None = None) -> None
- reset · method · L56-L66 — def reset(self, generation: int) -> None
- request · method · L68-L85 — def request(self, path: str, size: int, modified_ns: int, generation: int) -> None
- _start_next · method · L87-L111 — def _start_next(self) -> None
- _media_status · method · L113-L126 — def _media_status(self, status: QMediaPlayer.MediaStatus) -> None
- _on_media_error · method · L128-L129 — def _on_media_error(self, *_args: object) -> None
- _frame_ready · method · L131-L165 — def _frame_ready(self, frame: object) -> None
- _finish · method · L167-L182 — def _finish(self) -> None
- close · method · L184-L187 — def close(self) -> None
