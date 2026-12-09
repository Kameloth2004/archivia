# src/archivia/planner.py

- _contains_symlink · function · L19-L21 — def _contains_symlink(path: Path) -> bool
- propose_moves · function · L24-L114 — def propose_moves( destination: str | Path, category: str, db_path: Path = DEFAULT_DB, limit: int = MAX_PLAN_ITEMS, scan_id: int | None = None, ) -> dict[str, Any]
- summarize_consolidation · function · L118-L237 — def summarize_consolidation( destination: str | Path, category: str, db_path: Path = DEFAULT_DB, scan_id: int | None = None, max_candidates: int = 10000, ) -> dict[str, Any]
- propose_date_moves · function · L240-L380 — def propose_date_moves( destination: str | Path, category: str, db_path: Path = DEFAULT_DB, limit: int = MAX_PLAN_ITEMS, scan_id: int | None = None, ) -> dict[str, Any]
