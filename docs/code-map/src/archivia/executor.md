# src/archivia/executor.py

- _safe_path · function · L23-L31 — def _safe_path(path: Path) -> Path
- _inside_runtime · function · L34-L43 — def _inside_runtime(path: Path) -> tuple[Path, Path]
- _record · function · L46-L56 — def _record(journal: Path, event: str, source: Path, target: Path) -> None
- _exclusive_fixture_lock · function · L60-L87 — def _exclusive_fixture_lock(test_root: Path)
- execute_test_move · function · L90-L106 — def execute_test_move( plan: dict[str, Any], db_path: Path = DEFAULT_DB, *, approval: str, ) -> dict[str, Any]
- _execute_test_move_unlocked · function · L109-L224 — def _execute_test_move_unlocked( plan: dict[str, Any], db_path: Path = DEFAULT_DB, *, approval: str, ) -> dict[str, Any]
- inspect_test_journal · function · L227-L294 — def inspect_test_journal(test_directory: str | Path) -> dict[str, Any]
- rollback_interrupted_test_move · function · L297-L307 — def rollback_interrupted_test_move( test_directory: str | Path, *, approval: str, ) -> dict[str, Any]
- _rollback_interrupted_test_move_unlocked · function · L310-L361 — def _rollback_interrupted_test_move_unlocked( test_directory: str | Path, *, approval: str, ) -> dict[str, Any]
