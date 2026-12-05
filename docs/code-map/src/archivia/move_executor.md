# src/archivia/move_executor.py

- MoveSkippedError · class · L28-L33 — class MoveSkippedError(ValueError)
- preview_conflict_move · function · L37-L80 — def preview_conflict_move( plan: dict[str, Any] | None, relative_file: str, *, db_path: Path = DEFAULT_DB, scan_id: int | None = None, ) -> dict[str, Any]
- move_one_approved · function · L83-L282 — def move_one_approved( plan: dict[str, Any] | None, relative_file: str, *, db_path: Path = DEFAULT_DB, scan_id: int | None = None, approval: str = "", resolve_conflict: bool = False, approved_target_name: str | None = None, ) -> dict[str, Any]
