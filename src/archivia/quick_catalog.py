"""Read-only adapter for the Qt Quick explorer.

Reuse the V2 inventory and its extension classification. No database,
recursive scan, content decoding, or file mutation is performed here.
"""
from __future__ import annotations

import os
from pathlib import Path

from PySide6.QtCore import QObject, Property, QRunnable, QThreadPool, QUrl, Signal, Slot

from .inventory import inventory

PAGE_SIZE = 120
_STYLE = {
    "imagem": ("Imagens", "photo", "#456c7a"),
    "video": ("Vídeos", "video", "#46618d"),
    "audio": ("Áudios", "audio", "#76588e"),
    "documento": ("Documentos", "doc", "#395f91"),
    "planilha": ("Documentos", "sheet", "#287c58"),
    "apresentacao": ("Documentos", "doc", "#995b43"),
    "codigo": ("Outros", "code", "#287c58"),
}
_DEFAULT_STYLE = ("Outros", "doc", "#526b79")


def _format_size(value: int) -> str:
    if value < 1024:
        return f"{value} B"
    for unit in ("KB", "MB", "GB", "TB"):
        value /= 1024
        if value < 1024 or unit == "TB":
            return f"{value:.1f}".replace(".", ",") + " " + unit
    raise AssertionError("unreachable")


def read_folder(path: Path) -> tuple[list[dict], int]:
    """Map existing inventory records to presentation data, non-recursively."""
    path = Path(path)
    if path.is_symlink() or getattr(os.path, "isjunction", lambda _: False)(path):
        raise ValueError("Selecione uma pasta real, não um link.")
    report = inventory(path, recursive=False)
    rows = []
    for record in report["files"]:
        category, icon, tone = _STYLE.get(record["category"], _DEFAULT_STYLE)
        rows.append({
            "name": record["path"],
            "kind": record["extension"].lstrip(".").upper() or "ARQUIVO",
            "category": category,
            "icon": icon,
            "tone": tone,
            "size": _format_size(record["size_bytes"]),
            "art": "",
            "modified": record["modified_utc"],
        })
    return rows, len(report["errors"])


class _ScanEvents(QObject):
    finished = Signal(object, object, str)


class _ScanTask(QRunnable):
    def __init__(self, folder: Path, events: _ScanEvents):
        super().__init__()
        self.folder = folder
        self.events = events

    def run(self):
        try:
            rows, errors = read_folder(self.folder)
            self.events.finished.emit((str(self.folder), rows, errors), None, "")
        except Exception as exc:
            self.events.finished.emit(None, None, str(exc))


class QuickCatalog(QObject):
    """One scan at a time; publish a bounded page only on the GUI thread."""

    changed = Signal()
    folderChanged = Signal()
    busyChanged = Signal()
    messageChanged = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self._folder = ""
        self._rows = []
        self._limit = PAGE_SIZE
        self._busy = False
        self._message = ""
        self._pool = QThreadPool(self)
        self._pool.setMaxThreadCount(1)
        self._events = _ScanEvents(self)
        self._events.finished.connect(self._finished)

    @Property(str, notify=folderChanged)
    def folder(self):
        return self._folder

    @Property("QVariantList", notify=changed)
    def files(self):
        return self._rows[:self._limit]

    @Property(int, notify=changed)
    def total(self):
        return len(self._rows)

    @Property(bool, notify=changed)
    def hasMore(self):
        return len(self._rows) > self._limit

    @Property(bool, notify=busyChanged)
    def busy(self):
        return self._busy

    @Property(str, notify=messageChanged)
    def message(self):
        return self._message

    def _set_message(self, value):
        self._message = value
        self.messageChanged.emit()

    @Slot(QUrl)
    def openFolder(self, url):
        if self._busy:
            return
        if not url.isLocalFile() or not url.toLocalFile():
            self._set_message("Selecione uma pasta local válida.")
            return
        folder = Path(url.toLocalFile())
        self._busy = True
        self.busyChanged.emit()
        self._set_message("Lendo metadados da pasta...")
        self._pool.start(_ScanTask(folder, self._events))

    @Slot()
    def showDemo(self):
        if self._busy:
            return
        self._folder = ""
        self._rows = []
        self._limit = PAGE_SIZE
        self._set_message("")
        self.folderChanged.emit()
        self.changed.emit()

    @Slot()
    def loadMore(self):
        if not self._busy and self.hasMore:
            self._limit += PAGE_SIZE
            self.changed.emit()

    @Slot(object, object, str)
    def _finished(self, result, _unused, error):
        if result is None:
            self._set_message("Não foi possível ler a pasta: " + error)
        else:
            self._folder, self._rows, errors = result
            self._limit = PAGE_SIZE
            self.folderChanged.emit()
            self.changed.emit()
            self._set_message(f"Leitura parcial: {errors} erro(s)." if errors else "")
        self._busy = False
        self.busyChanged.emit()
