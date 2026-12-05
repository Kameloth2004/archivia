# src/archivia/gui_presentation.py

- catalog_filters · function · L14-L29 — def catalog_filters( *, category: str | None, scan_id: int | None, name: str, extension: str, scope: str, date_from: str, date_to: str, date_format: str, sort_by: str, ) -> dict[str, Any]
- previous_page · function · L32-L36 — def previous_page(current: int) -> int
- next_page · function · L39-L44 — def next_page(current: int, total: int) -> int
- summary_report · function · L47-L57 — def summary_report(result: dict[str, Any]) -> str
- inventory_report · function · L60-L69 — def inventory_report(result: dict[str, Any]) -> str
- agent_report · function · L72-L88 — def agent_report(result: dict[str, Any]) -> tuple[str, str]
- recursive_plan_report · function · L91-L125 — def recursive_plan_report(result: dict[str, Any]) -> str | None
