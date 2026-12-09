"""Small, thread-safe execution trace; no image content or input paths."""
from datetime import datetime, timezone
import json
import os
from pathlib import Path
from threading import Lock
import time

STAGES = {
    "prepare": "Preparando imagem e solicitação",
    "launch": "Iniciando Python externo",
    "imports": "Importando bibliotecas do modelo",
    "load": "Carregando pesos",
    "infer": "Executando inferência neural",
    "sync": "Aguardando sincronização CUDA",
    "save": "Gravando resultado temporário",
    "exit": "Aguardando encerramento do Python externo",
    "receive": "Validando relatório e recebendo imagem",
    "metrics": "Calculando métricas do modelo",
    "blend": "Compondo intensidade e métricas da prévia",
    "render": "Renderizando prévia no editor",
    "cancel": "Cancelamento solicitado",
    "stopping": "Encerrando subprocesso",
    "done": "Prévia neural pronta",
    "cancelled": "Processamento cancelado",
    "failed": "Falha no processamento",
}
TERMINAL = frozenset(("done", "cancelled", "failed"))


def last_trace_path():
    base = Path(os.environ.get("LOCALAPPDATA") or Path.home()/".archivia")
    return base/"ArchivIA"/"logs"/"kandinsky-last.jsonl"


class AiRunTrace:
    """Keep the latest run's bounded stage log, with an in-memory fallback."""
    def __init__(self, path=None):
        self.path = Path(path) if path is not None else last_trace_path()
        self._lock = Lock()
        self._started = time.monotonic()
        self._stage = "prepare"
        self._stage_started = self._started
        self._log_ok = True
        self._events = 0
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            self.path.write_text("", encoding="utf-8")
        except OSError:
            self._log_ok = False
        self.mark("prepare")

    def mark(self, stage, *, detail=None):
        if stage not in STAGES:
            raise ValueError("Unknown AI stage")
        with self._lock:
            if self._stage in TERMINAL:
                return
            if self._stage in ("cancel", "stopping") and stage not in ("stopping", "cancelled", "failed"):
                return
            now = time.monotonic()
            self._stage = stage
            self._stage_started = now
            event = {"utc": datetime.now(timezone.utc).isoformat(),
                     "elapsed_seconds": round(now-self._started, 3),
                     "stage": stage}
            if detail is not None:
                event["detail"] = str(detail)[:120]
            if self._log_ok and self._events < 100:
                try:
                    with self.path.open("a", encoding="utf-8") as file:
                        file.write(json.dumps(event, ensure_ascii=False)+"\n")
                    self._events += 1
                except OSError:
                    self._log_ok = False

    def snapshot(self):
        with self._lock:
            now = time.monotonic()
            return self._stage, now-self._started, now-self._stage_started, self._log_ok
