# src/archivia/verified_copy.py

- _journal · function · L24-L35 — def _journal(journal: Path, event: str, source: Path, target: Path) -> None
- _fingerprint · function · L38-L76 — def _fingerprint(source: Path, target: Path) -> tuple[str, str, os.stat_result]
- _validate_plan · function · L79-L123 — def _validate_plan(plan: dict[str, Any], db_path: Path) -> tuple[Path, Path, Path]
- copy_verified_test_file · function · L126-L209 — def copy_verified_test_file( plan: dict[str, Any], db_path: Path = DEFAULT_DB, *, approval: str, ) -> dict[str, Any]
- inspect_verified_copy_test · function · L212-L345 — def inspect_verified_copy_test(test_directory: str | Path) -> dict[str, Any]
- _existing_regular · function · L293-L299 — def _existing_regular(path: Path) -> bool
- digest · function · L307-L319 — def digest(path: Path) -> str
- reconcile_published_test_copy · function · L348-L417 — def reconcile_published_test_copy( test_directory: str | Path, *, approval: str, ) -> dict[str, Any]
- stable_digest · function · L376-L398 — def stable_digest(path: Path) -> str
