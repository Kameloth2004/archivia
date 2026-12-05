# src/archivia/move_pipeline.py

- _event · function · L27-L38 — def _event(journal: Path, stage: str, source: Path, target: Path, **details: Any) -> None
- _digest · function · L41-L60 — def _digest(path: Path) -> tuple[str, os.stat_result]
- _verify_plan · function · L63-L104 — def _verify_plan(plan: dict[str, Any], database: Path) -> tuple[Path, Path, Path]
- move_verified_test_file · function · L107-L215 — def move_verified_test_file( plan: dict[str, Any], db_path: Path = DEFAULT_DB, *, approval: str, ) -> dict[str, Any]
