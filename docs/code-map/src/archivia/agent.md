# src/archivia/agent.py

- dispatch_tool · function · L293-L463 — def dispatch_tool(name: str, arguments: dict[str, Any], db_path: Path = DEFAULT_DB, context_scan_id: int | None = None, previous_plan: dict[str, Any] | None = None) -> dict[str, Any]
- _ollama_chat · function · L466-L480 — def _ollama_chat(payload: dict[str, Any], timeout: float = 120) -> dict[str, Any]
- ask_agent · function · L483-L560 — def ask_agent(prompt: str, model: str, db_path: Path = DEFAULT_DB, context_scan_id: int | None = None, previous_plan: dict[str, Any] | None = None, *, catalog_only: bool = False) -> dict[str, Any]
- FolderCatalogSession · class · L564-L665 — class FolderCatalogSession
- __init__ · method · L571-L579 — def __init__(self, folder: str | Path) -> None
- ready · method · L582-L583 — def ready(self) -> bool
- refresh · method · L585-L607 — def refresh(self, *, recursive: bool = True) -> None
- analyze_source · method · L609-L617 — def analyze_source(self, *, recursive: bool = True) -> dict[str, Any]
- prepare_recursive_plan · method · L619-L634 — def prepare_recursive_plan( self, destination: str | Path, category: str = "imagem", *, recursive: bool = True, ) -> dict[str, Any]
- ask · method · L636-L655 — def ask(self, prompt: str, model: str) -> dict[str, Any]
- close · method · L657-L665 — def close(self) -> None
- ask_agent_for_folder · function · L668-L683 — def ask_agent_for_folder(prompt: str, model: str, folder: str | Path) -> dict[str, Any]
