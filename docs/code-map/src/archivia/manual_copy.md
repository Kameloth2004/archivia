# src/archivia/manual_copy.py

- _digest · function · L27-L48 — def _digest(path: Path) -> tuple[str, os.stat_result]
- _record · function · L51-L59 — def _record(path: Path, event: str, source: Path, target: Path, **details: Any) -> None
- preview_manual_image_copy · function · L62-L84 — def preview_manual_image_copy(source_file: str | Path, destination_folder: str | Path) -> dict[str, Any]
- copy_manual_image_verified · function · L87-L177 — def copy_manual_image_verified( source_file: str | Path, destination_folder: str | Path, *, approved_source: str, approved_destination: str, ) -> dict[str, Any]
