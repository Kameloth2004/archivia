# src/archivia/catalog.py

- store_inventory · function · L41-L85 — def store_inventory(result: dict[str, Any], db_path: Path = DEFAULT_DB) -> dict[str, Any]
- scan_for_folder · function · L89-L115 — def scan_for_folder(folder: str | Path, db_path: Path = DEFAULT_DB) -> int
- query_catalog · function · L118-L162 — def query_catalog( db_path: Path = DEFAULT_DB, category: str | None = None ) -> dict[str, Any]
- catalog_summary · function · L165-L209 — def catalog_summary(db_path: Path = DEFAULT_DB, scan_id: int | None = None) -> dict[str, Any]
- query_catalog_page · function · L212-L347 — def query_catalog_page( db_path: Path = DEFAULT_DB, category: str | None = None, page: int = 1, page_size: int = 50, scan_id: int | None = None, name_contains: str | None = None, extension: str | None = None, search_scope: str = "path", date_from: str | None = None, date_to: str | None = None, sort_by: str = "name", ) -> dict[str, Any]
- validate_date · function · L235-L246 — def validate_date(value: str | None, label: str) -> str | None
- escape_like · function · L258-L259 — def escape_like(value: str) -> str
- list_catalog_scans · function · L350-L371 — def list_catalog_scans(db_path: Path = DEFAULT_DB, limit: int = 100) -> list[dict[str, Any]]
- catalog_origins_summary · function · L374-L427 — def catalog_origins_summary(db_path: Path = DEFAULT_DB) -> dict[str, Any]
