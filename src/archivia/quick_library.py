"""Independent SQLite library and read-only local agent for Qt Quick."""
from pathlib import Path

from PySide6.QtCore import QObject, Property, QRunnable, QThreadPool, QStandardPaths, Signal, Slot

from .agent import ask_agent
from .duplicates import verify_snapshot_duplicate_candidates
from .quick_ollama import list_models
from .catalog import catalog_summary, list_catalog_scans, query_catalog_page, catalog_origins_summary
from .cataloging import catalog_verified_preview
from .explorer_paths import safe_directory
from .gui_helpers import validate_gui_result
from .inventory import CATEGORIES, CATEGORY_LABELS, inventory
from .preview import preview_inventory_page


def default_database():
    base = QStandardPaths.writableLocation(QStandardPaths.StandardLocation.GenericDataLocation)
    if not base:
        raise RuntimeError("Diretório local indisponível.")
    return Path(base) / "ArchivIA" / "V3" / "catalogo.sqlite3"


class _Events(QObject):
    done = Signal(str, object, str)


class _Task(QRunnable):
    def __init__(self, mode, operation, events):
        super().__init__()
        self.mode, self.operation, self.events = mode, operation, events

    def run(self):
        try:
            self.events.done.emit(self.mode, self.operation(), "")
        except Exception as exc:
            self.events.done.emit(self.mode, None, str(exc))


class QuickLibrary(QObject):
    changed = Signal()
    busyChanged = Signal()

    def __init__(self, parent=None, database=None):
        super().__init__(parent)
        self._db = Path(database) if database is not None else default_database()
        self._busy = False
        self._message = ""
        self._preview = None
        self._history = []
        self._scan = 0
        self._page = {}
        self._summary = {}
        self._answer = ""
        self._filters = ("", "", "", "", "", "name", "path")
        self._recursive = False
        self._origins = {}
        self._models = []
        self._duplicates = {}
        self._pool = QThreadPool(self)
        self._pool.setMaxThreadCount(1)
        self._events = _Events(self)
        self._events.done.connect(self._finished)

    @Property(str, constant=True)
    def database(self):
        return str(self._db)

    @Property(bool, notify=busyChanged)
    def busy(self):
        return self._busy

    @Property(str, notify=changed)
    def message(self):
        return self._message

    @Property("QVariantList", constant=True)
    def categories(self):
        return [{"key": "", "label": "Todas"}] + [
            {"key": key, "label": CATEGORY_LABELS[key]} for key in CATEGORIES]

    @Property("QVariantMap", notify=changed)
    def previewSummary(self):
        return self._preview["summary"] if self._preview is not None else {}

    @Property(str, notify=changed)
    def previewRoot(self):
        return self._preview["root"] if self._preview else ""

    @Property("QVariantList", notify=changed)
    def previewRows(self):
        return preview_inventory_page(self._preview, page_size=50)["files"] if self._preview else []

    @Property(bool, notify=changed)
    def canSave(self):
        return bool(self._preview is not None and not self._preview["errors"])

    @Property("QVariantList", notify=changed)
    def history(self):
        return self._history

    @Property(int, notify=changed)
    def scanId(self):
        return self._scan

    @Property("QVariantMap", notify=changed)
    def summary(self):
        return self._summary

    @Property("QVariantList", notify=changed)
    def rows(self):
        return self._page.get("files", [])

    @Property(int, notify=changed)
    def page(self):
        return self._page.get("page", 1)

    @Property(int, notify=changed)
    def pages(self):
        return self._page.get("pages", 0)

    @Property(int, notify=changed)
    def count(self):
        return self._page.get("count", 0)

    @Property(str, notify=changed)
    def answer(self):
        return self._answer

    def _start(self, mode, operation):
        if self._busy:
            return
        self._busy = True
        self._message = "Processando..."
        self.busyChanged.emit()
        self.changed.emit()
        self._pool.start(_Task(mode, operation, self._events))

    @Property("QVariantMap", notify=changed)
    def origins(self):
        return self._origins

    @Property("QStringList", notify=changed)
    def models(self):
        return self._models

    @Property("QVariantMap", notify=changed)
    def duplicates(self):
        return self._duplicates

    @Property(bool, notify=changed)
    def previewRecursive(self):
        return self._recursive

    @Slot()
    def loadOrigins(self):
        if not self._busy:
            self._origins = {}
            self._start("origins", lambda: catalog_origins_summary(self._db))

    @Slot()
    def discoverModels(self):
        if not self._busy:
            self._models = []
            self._start("models", list_models)

    @Slot(str, int, int, int)
    def findDuplicates(self, category, candidates, file_mib, total_mib):
        if self._busy or not self._scan:
            return
        scan = self._scan
        self._duplicates = {}
        self._start("duplicates", lambda: verify_snapshot_duplicate_candidates(
            db_path=self._db, scan_id=scan, category=category or None,
            max_candidates=candidates, max_file_bytes=file_mib * 1024 * 1024,
            max_total_bytes=total_mib * 1024 * 1024))

    @Slot(str)
    @Slot(str, bool)
    def examine(self, folder, recursive=False):
        if self._busy:
            return
        self._preview = None
        self._recursive = recursive
        def operation():
            path = Path(folder).absolute()
            if not folder or safe_directory(path, path) is None:
                raise ValueError("Selecione uma pasta real no Explorador.")
            result = inventory(path, recursive=recursive)
            validate_gui_result("inventory_preview", result)
            return result
        self._start("preview", operation)

    @Slot(str)
    def save(self, current_folder):
        if self._busy or not self.canSave or current_folder != self.previewRoot:
            return
        preview = self._preview
        recursive = self._recursive
        def operation():
            path = Path(preview["root"])
            if safe_directory(path, path) is None:
                raise ValueError("A origem não está mais disponível.")
            if self._db.resolve().parent == path.resolve() or (recursive and path.resolve() in self._db.resolve().parents):
                raise ValueError("Escolha uma origem diferente da pasta do banco.")
            return catalog_verified_preview(preview, self._db, recursive=recursive)
        self._start("save", operation)

    @Slot()
    def loadHistory(self):
        def operation():
            if not self._db.exists():
                return []
            rows = list_catalog_scans(self._db)
            validate_gui_result("history", rows)
            return rows
        self._start("history", operation)

    def _load_page(self, scan, page, name, category, extension, date_from="", date_to="", sort="name", scope="path"):
        result = query_catalog_page(self._db, scan_id=scan, page=page, page_size=50,
                                    name_contains=name, category=category or None,
                                    extension=extension, date_from=date_from, date_to=date_to,
                                    sort_by=sort, search_scope=scope)
        validate_gui_result("catalog_page", result)
        summary = catalog_summary(self._db, scan_id=scan)
        return result, summary, (name, category, extension, date_from, date_to, sort, scope)

    @Slot(int, str)
    def selectScan(self, scan, category):
        if self._busy or scan < 1 or not any(r["id"] == scan for r in self._history):
            return
        self._start("page", lambda: self._load_page(scan, 1, "", category, ""))

    @Slot(str, str, str)
    def search(self, name, category, extension):
        if self._busy or not self._scan:
            return
        scan = self._scan
        self._start("page", lambda: self._load_page(scan, 1, name, category, extension))

    @Slot(str, str, str, str, str, str, str)
    def searchAdvanced(self, name, category, extension, date_from, date_to, sort, scope):
        if self._busy or not self._scan:
            return
        scan = self._scan
        self._start("page", lambda: self._load_page(scan, 1, name, category, extension,
                                                    date_from, date_to, sort, scope))

    @Slot(int)
    def turnPage(self, delta):
        if self._busy or not self._scan or delta not in (-1, 1):
            return
        target = self.page + delta
        if not 1 <= target <= self.pages:
            return
        scan, filters = self._scan, self._filters
        self._start("page", lambda: self._load_page(scan, target, *filters))

    @Slot(str, str)
    def ask(self, prompt, model):
        if self._busy or not self._scan or not prompt.strip() or not model.strip():
            return
        scan = self._scan
        self._answer = ""
        def operation():
            result = ask_agent(prompt, model, self._db, context_scan_id=scan, catalog_only=True)
            validate_gui_result("agent", result)
            return result
        self._start("agent", operation)

    @Slot(str, object, str)
    def _finished(self, mode, result, error):
        self._busy = False
        self._message = error or ""
        if error:
            if mode == "save":
                self._preview = None
            if mode == "agent":
                self._answer = ""
        elif mode == "preview":
            self._preview = result
            self._message = ("Prévia contém erros; gravação indisponível."
                             if result["errors"] else "Prévia pronta. Confirme para gravar.")
        elif mode == "save":
            self._preview = None
            self._message = f"Snapshot #{result['scan_id']} gravado. Atualize o histórico."
        elif mode == "history":
            self._history = result
            self._message = f"{len(result)} snapshots recentes."
        elif mode == "page":
            page, summary, filters = result
            if self._scan != page["scan_id"]:
                self._answer = ""
                self._duplicates = {}
            self._page, self._summary, self._filters = page, summary, filters
            self._scan = page["scan_id"]
        elif mode == "agent":
            self._answer = result["answer"]
        elif mode == "origins":
            self._origins = result
        elif mode == "models":
            self._models = result
            self._message = f"{len(result)} modelos locais."
        elif mode == "duplicates":
            self._duplicates = result
        self.busyChanged.emit()
        self.changed.emit()
