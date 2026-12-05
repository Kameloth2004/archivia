# src/archivia/queue_move.py

- move_queue_approved · function · L17-L94 — def move_queue_approved( plan: dict[str, Any] | None, files: list[str], *, db_path: Path = DEFAULT_DB, scan_id: int | None = None, approval: str = "", progress: Callable[[dict[str, Any]], None] | None = None, interrupted: Callable[[], bool] | None = None, ) -> dict[str, Any]
