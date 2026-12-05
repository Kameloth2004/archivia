# src/archivia/batch_move.py

- move_batch_approved · function · L17-L84 — def move_batch_approved( plan: dict[str, Any] | None, files: list[str], *, db_path: Path = DEFAULT_DB, scan_id: int | None = None, approval: str = "", progress: Callable[[dict[str, Any]], None] | None = None, ) -> dict[str, Any]
