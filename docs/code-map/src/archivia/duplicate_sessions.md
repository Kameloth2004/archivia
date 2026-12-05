# src/archivia/duplicate_sessions.py

- _validate_positive · function · L25-L27 — def _validate_positive(value: int, maximum: int, label: str) -> None
- _where · function · L30-L31 — def _where(category: str | None) -> str
- ProgressiveDuplicateSession · class · L34-L217 — class ProgressiveDuplicateSession
- __init__ · method · L41-L94 — def __init__( self, db_path: Path = DEFAULT_DB, category: str | None = None, scan_id: int | None = None, ) -> None
- done · method · L97-L98 — def done(self) -> bool
- next_batch · method · L100-L176 — def next_batch( self, batch_size: int = 100, max_file_bytes: int = MAX_FILE_BYTES, max_total_bytes: int = 64 * 1024 * 1024, progress: Callable[[dict[str, int | str]], None] | None = None, ) -> dict[str, Any]
- summary · method · L178-L217 — def summary( self, batch_selected: int = 0, batch_hashed: int = 0, batch_bytes: int = 0, ) -> dict[str, Any]
