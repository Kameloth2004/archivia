"""Supervised moves using existing executors and a Python-owned plan."""
from pathlib import Path
from threading import Event
from uuid import uuid4
import json

from PySide6.QtCore import QObject, Property, QThreadPool, QUrl, Signal, Slot

from .agent import FolderCatalogSession
from .batch_move import MAX_BATCH_FILES, move_batch_approved
from .queue_move import MAX_QUEUE_FILES, move_queue_approved
from .move_executor import APPROVAL_PHRASE, move_one_approved, preview_conflict_move
from .explorer_paths import safe_directory, _junction
from .planner import _contains_symlink
from .quick_library import _Events, _Task
from .quick_operation_history import begin_operation, finish_operation, operation_history, operation_detail


class QuickOrganization(QObject):
    changed = Signal()
    busyChanged = Signal()
    progressChanged = Signal()
    _progress = Signal(object)

    def __init__(self, parent=None, database=None):
        super().__init__(parent)
        self._audit = Path(database).with_name("operacoes-v3.sqlite3")
        self._session = None
        self._plan = None
        self._token = ""
        self._conflict = None
        self._busy = False
        self._moving = False
        self._message = ""
        self._result = ""
        self._history = []
        self._status = ""
        self._page = 1
        self._stop = Event()
        self._pool = QThreadPool(self)
        self._pool.setMaxThreadCount(1)
        self._events = _Events(self)
        self._events.done.connect(self._finished)
        self._progress.connect(self._on_progress)

    @Property(bool, notify=busyChanged)
    def busy(self):
        return self._busy

    @Property(bool, notify=busyChanged)
    def moving(self):
        return self._moving

    @Property(str, notify=changed)
    def message(self):
        return self._message

    @Property(str, notify=progressChanged)
    def progress(self):
        return self._status

    @Property(str, notify=changed)
    def resultText(self):
        return self._result

    @Property(str, notify=changed)
    def token(self):
        return self._token

    @Property(str, constant=True)
    def approvalPhrase(self):
        return APPROVAL_PHRASE

    @Property("QVariantMap", notify=changed)
    def planSummary(self):
        return {k: v for k, v in self._plan.items() if k != "actions"} if self._plan else {}

    @Property("QVariantList", notify=changed)
    def actions(self):
        return self._plan["actions"][(self._page-1)*100:self._page*100] if self._plan else []

    @Property(int, notify=changed)
    def page(self):
        return self._page

    @Property(int, notify=changed)
    def pages(self):
        return (len(self._plan["actions"])+99)//100 if self._plan else 0

    @Property("QVariantMap", notify=changed)
    def conflict(self):
        return self._conflict or {}

    @Property("QVariantList", notify=changed)
    def history(self):
        return self._history

    def _start(self, mode, operation):
        if self._busy:
            return
        self._busy = True
        self._moving = mode == "move"
        self._message = "Processando..."
        self._status = ""
        self._stop.clear()
        self.busyChanged.emit()
        self.changed.emit()
        self.progressChanged.emit()
        self._pool.start(_Task(mode, operation, self._events))

    def _clear(self):
        self._plan = None
        self._token = ""
        self._conflict = None
        self._page = 1
        if self._session is not None:
            self._session.close()
            self._session = None

    @Slot()
    def invalidate(self):
        if not self._busy:
            self._clear()
            self.changed.emit()

    def _validate_scope(self, root, target):
        for path in (root, target):
            if (safe_directory(path, path) is None or _contains_symlink(path)
                    or any(_junction(part) for part in (path, *path.parents))):
                raise ValueError("Origem ou destino inválido.")
            data = self._audit.resolve().parent
            resolved = path.resolve()
            if resolved == data or resolved in data.parents or data in resolved.parents:
                raise ValueError("A pasta de dados do aplicativo não pode participar da movimentação.")

    @Slot(str, QUrl, str, bool)
    def prepare(self, source, destination, category, recursive):
        if self._busy:
            return
        self._clear()
        self._result = ""
        def operation():
            if not source or not destination.isLocalFile() or not destination.toLocalFile():
                raise ValueError("Selecione origem e destino locais.")
            root = Path(source).absolute()
            target = Path(destination.toLocalFile()).absolute()
            self._validate_scope(root, target)
            session = FolderCatalogSession(root)
            try:
                plan = session.prepare_recursive_plan(target, category, recursive=recursive)
                return session, plan
            except BaseException:
                session.close()
                raise
        self._start("plan", operation)

    @Slot(int)
    def turnPage(self, delta):
        if not self._busy and delta in (-1, 1) and 1 <= self._page + delta <= self.pages:
            self._page += delta
            self.changed.emit()

    @Slot(str)
    def inspectConflict(self, name):
        if self._busy or not self._complete():
            return
        self._conflict = None
        plan, session = self._plan, self._session
        self._start("conflict", lambda: preview_conflict_move(
            plan, name, db_path=session._db, scan_id=session._scan_id))

    def _complete(self):
        return bool(self._plan and self._session and self._session.ready
                    and self._plan.get("complete") is True and self._plan.get("pending") == 0)

    @Slot(str, str, str, "QVariantList", str)
    def execute(self, token, approval, mode, selected, current_source):
        if (self._busy or not self._complete() or not token or token != self._token
                or approval != APPROVAL_PHRASE or current_source != self._plan["root"]):
            return
        plan, session = self._plan, self._session
        permitted = {a["file"] for a in plan["actions"]
                     if a["status"] == "proposto" and a["reason"] is None}
        target = None
        if mode == "conflict":
            if not self._conflict or list(selected) != [self._conflict["file"]]:
                return
            names = list(selected)
            target = self._conflict["suggested_filename"]
        elif mode in ("one", "batch", "queue"):
            names = list(selected)
            if mode == "queue":
                names = [a["file"] for a in plan["actions"] if a["file"] in permitted]
            maximum = {"one": 1, "batch": MAX_BATCH_FILES, "queue": MAX_QUEUE_FILES}[mode]
            if (not 1 <= len(names) <= maximum or any(not isinstance(n, str) for n in names)
                    or len(set(names)) != len(names) or not set(names) <= permitted):
                return
        else:
            return
        self._token = ""
        self._result = ""
        def operation():
            self._validate_scope(Path(plan["root"]), Path(plan["destination"]))
            audit_id = begin_operation(self._audit, mode, plan["root"], plan["destination"], names, target)
            kwargs = dict(db_path=session._db, scan_id=session._scan_id, approval=approval)
            try:
                if mode == "queue":
                    result = move_queue_approved(plan, names, **kwargs, progress=self._progress.emit,
                                                 interrupted=self._stop.is_set)
                elif mode == "batch":
                    result = move_batch_approved(plan, names, **kwargs, progress=self._progress.emit)
                else:
                    result = move_one_approved(plan, names[0], **kwargs, resolve_conflict=mode == "conflict",
                                               approved_target_name=target)
            except Exception as exc:
                finish_operation(self._audit, audit_id, "erro", {"error": str(exc)})
                raise
            try:
                finish_operation(self._audit, audit_id, "retorno_registrado", result)
            except Exception as exc:
                result = {"executor_result": result, "audit_warning": str(exc)}
            return result
        self._start("move", operation)

    @Slot()
    def stop(self):
        if self._moving:
            self._stop.set()

    @Slot()
    def loadHistory(self):
        self._start("history", lambda: operation_history(self._audit))

    @Slot(str)
    def inspectHistory(self, token):
        if not self._busy and any(row["id"] == token for row in self._history):
            self._start("detail", lambda: operation_detail(self._audit, token))

    @Slot(object)
    def _on_progress(self, value):
        self._status = f"{value.get('processed', 0)}/{value.get('total', 0)} — {value.get('status', '')}"
        self.progressChanged.emit()

    @Slot(str, object, str)
    def _finished(self, mode, result, error):
        self._busy = False
        self._moving = False
        self._message = error or ""
        if mode == "plan" and not error:
            self._session, self._plan = result
            self._token = uuid4().hex
            self._message = "Prévia somente leitura. Confira origem, destino e ações."
        elif mode == "conflict" and not error:
            self._conflict = result
            self._message = "Conteúdos diferentes confirmados; confira o novo nome."
        elif mode == "move":
            self._clear()
            self._result = json.dumps(result, ensure_ascii=False, indent=2) if not error else error
            self._message = "Operação encerrada. Atualize o Explorador e gere novo inventário." if not error else error
        elif mode == "history" and not error:
            self._history = result
        elif mode == "detail" and not error:
            self._result = json.dumps(result, ensure_ascii=False, indent=2)
        self.busyChanged.emit()
        self.changed.emit()

    @Slot()
    def shutdown(self):
        if not self._busy:
            self._clear()
