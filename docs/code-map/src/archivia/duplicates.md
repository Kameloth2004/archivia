# src/archivia/duplicates.py

- _is_symlink_component · function · L23-L27 — def _is_symlink_component(path: Path) -> bool
- _candidate_path · function · L30-L42 — def _candidate_path(root: Path, relative_path: str) -> Path
- _sha256_checked · function · L45-L76 — def _sha256_checked(path: Path, expected_size: int, expected_modified: str) -> str
- verify_duplicate_hashes · function · L79-L219 — def verify_duplicate_hashes( db_path: Path = DEFAULT_DB, category: str | None = None, scan_id: int | None = None, limit: int = 50, max_file_bytes: int = MAX_FILE_BYTES, max_total_bytes: int = 64 * 1024 * 1024, progress: Callable[[dict[str, Any]], None] | None = None, ) -> dict[str, Any]
- report · function · L106-L110 — def report(phase: str, processed: int, total: int) -> None
- verify_snapshot_duplicate_candidates · function · L226-L406 — def verify_snapshot_duplicate_candidates( db_path: Path = DEFAULT_DB, category: str | None = None, scan_id: int | None = None, max_candidates: int = 1000, max_file_bytes: int = MAX_FILE_BYTES, max_total_bytes: int = 64 * 1024 * 1024, progress: Callable[[dict[str, Any]], None] | None = None, ) -> dict[str, Any]
- report · function · L262-L264 — def report(phase: str, processed: int, total: int) -> None
