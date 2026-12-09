# src/archivia/metadata/xmp_reader.py

- is_xmp_key · function · L18-L19 — def is_xmp_key(name: str) -> bool
- _decoded · function · L22-L27 — def _decoded(raw: bytes | str) -> str
- parse_xmp · function · L30-L114 — def parse_xmp(raw: bytes | str) -> tuple[list[dict[str, Any]], dict[str, str]]
- qname · function · L60-L65 — def qname(name: str) -> str
- xmp_from_image_info · function · L117-L138 — def xmp_from_image_info(info: dict[str, Any]) -> tuple[list[dict], list[dict], list[str]]
