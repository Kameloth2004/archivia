# src/archivia/manual_pilot.py

- _check_plain · function · L27-L34 — def _check_plain(path: Path) -> Path
- _read_hash · function · L37-L56 — def _read_hash(path: Path) -> tuple[str, os.stat_result]
- ManualCopyPreview · class · L60-L67 — class ManualCopyPreview
- preview_manual_copy · function · L70-L91 — def preview_manual_copy(root: str | Path, source: str | Path, destination_dir: str | Path) -> ManualCopyPreview
- _journal · function · L94-L102 — def _journal(path: Path, event: str, source: Path, target: Path, **extra: object) -> None
- prepare_manual_copy · function · L105-L194 — def prepare_manual_copy(preview: ManualCopyPreview, *, approval: str) -> dict[str, object]
