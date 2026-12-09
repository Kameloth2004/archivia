# src/archivia/agent.py

- dispatch_tool · function · L293-L463 — def dispatch_tool(name: str, arguments: dict[str, Any], db_path: Path = DEFAULT_DB, context_scan_id: int | None = None, previous_plan: dict[str, Any] | None = None) -> dict[str, Any]
- _ollama_chat · function · L466-L480 — def _ollama_chat(payload: dict[str, Any], timeout: float = 120) -> dict[str, Any]
- ask_agent · function · L483-L551 — def ask_agent(prompt: str, model: str, db_path: Path = DEFAULT_DB, context_scan_id: int | None = None, previous_plan: dict[str, Any] | None = None) -> dict[str, Any]
- FolderCatalogSession · class · L555-L656 — class FolderCatalogSession
- __init__ · method · L562-L570 — def __init__(self, folder: str | Path) -> None
- ready · method · L573-L574 — def ready(self) -> bool
- refresh · method · L576-L598 — def refresh(self, *, recursive: bool = True) -> None
- analyze_source · method · L600-L608 — def analyze_source(self, *, recursive: bool = True) -> dict[str, Any]
- prepare_recursive_plan · method · L610-L625 — def prepare_recursive_plan( self, destination: str | Path, category: str = "imagem", *, recursive: bool = True, ) -> dict[str, Any]
- ask · method · L627-L646 — def ask(self, prompt: str, model: str) -> dict[str, Any]
- close · method · L648-L656 — def close(self) -> None
- ask_agent_for_folder · function · L659-L674 — def ask_agent_for_folder(prompt: str, model: str, folder: str | Path) -> dict[str, Any]
