# src/archivia/planner.py

- _contains_symlink · function · L19-L22 — def _contains_symlink(path: Path) -> bool
- propose_moves · function · L25-L115 — def propose_moves( destination: str | Path, category: str, db_path: Path = DEFAULT_DB, limit: int = MAX_PLAN_ITEMS, scan_id: int | None = None, ) -> dict[str, Any]
- summarize_consolidation · function · L119-L238 — def summarize_consolidation( destination: str | Path, category: str, db_path: Path = DEFAULT_DB, scan_id: int | None = None, max_candidates: int = 10000, ) -> dict[str, Any]
- propose_date_moves · function · L241-L381 — def propose_date_moves( destination: str | Path, category: str, db_path: Path = DEFAULT_DB, limit: int = MAX_PLAN_ITEMS, scan_id: int | None = None, ) -> dict[str, Any]
