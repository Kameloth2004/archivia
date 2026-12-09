# src/archivia/metadata/reader.py

- _display · function · L28-L55 — def _display(value: Any, depth: int = 0) -> str
- _image_groups · function · L58-L174 — def _image_groups(candidate: Path) -> list[dict[str, Any]]
- _raw_xmp_sections · function · L177-L185 — def _raw_xmp_sections(candidate: Path) -> list[dict[str, str]]
- read_file_metadata · function · L188-L277 — def read_file_metadata(path: str | Path) -> dict[str, Any]
- _finalize · function · L280-L304 — def _finalize(result: dict[str, Any]) -> dict[str, Any]
- format_metadata_report · function · L307-L326 — def format_metadata_report(result: dict[str, Any]) -> str
