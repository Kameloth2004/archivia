"""Read-only adapter for the Qt Quick explorer.

Reuse the V2 inventory and its extension classification. No database,
recursive scan or file mutation is performed here. Thumbnails are delegated.
"""
from __future__ import annotations

import os
from pathlib import Path
from uuid import uuid4

from PySide6.QtCore import QObject, Property, QRunnable, QThreadPool, QTimer, QUrl, Signal, Slot

from .inventory import inventory
from .explorer_paths import _junction, safe_directory
from .file_identity import file_identity
from .quick_thumbnails import IMAGE_EXTENSIONS, MAX_BYTES, valid_item
from .quick_metadata import MetadataTask

PAGE_SIZE = 120
MAX_VIDEO_PENDING = 256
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


def read_folder(path: Path, root: Path | None = None):
    """Map existing inventory records to presentation data, non-recursively."""
    path = Path(path).absolute()
    root = Path(root or path).absolute()
    if safe_directory(root, path) is None:
        raise ValueError("Selecione uma pasta real dentro da origem.")
    report = inventory(path, recursive=False)
    rows = []
    thumbnails = {}
    generation = uuid4().hex
    errors = len(report["errors"])
    with os.scandir(path) as entries:
        for entry in entries:
            try:
                candidate = Path(entry.path)
                if entry.is_dir(follow_symlinks=False) and safe_directory(root, candidate) is not None:
                    rows.append({"name": entry.name, "kind": "PASTA", "category": "Pastas",
                                 "icon": "folder", "tone": "#a67936", "size": "—",
                                 "art": "", "thumbnail": "", "modified": ""})
            except OSError:
                errors += 1
    rows.sort(key=lambda row: row["name"].casefold())
    for record in report["files"]:
        category, icon, tone = _STYLE.get(record["category"], _DEFAULT_STYLE)
        source = path / record["path"]
        thumbnail = ""
        key = ""
        try:
            if not source.is_symlink() and not _junction(source) and source.is_file():
                key = generation + "-" + str(len(thumbnails))
                thumbnails[key] = (root, source, file_identity(source.stat(follow_symlinks=False)))
                if record["size_bytes"] <= MAX_BYTES and (record["extension"] in IMAGE_EXTENSIONS or record["category"] == "audio"):
                    thumbnail = "image://quickthumb/" + key
        except OSError:
            errors += 1
        rows.append({
            "thumbnail": thumbnail,
            "ref": key,
            "canRestore": bool(key and record["extension"] in IMAGE_EXTENSIONS),
            "name": record["path"],
            "kind": record["extension"].lstrip(".").upper() or "ARQUIVO",
            "category": category,
            "icon": icon,
            "tone": tone,
            "size": _format_size(record["size_bytes"]),
            "art": "",
            "modified": record["modified_utc"],
        })
    return rows, errors, thumbnails


class _ScanEvents(QObject):
    finished = Signal(object, str)
    metadataFinished = Signal(object, str)


class _ScanTask(QRunnable):
    def __init__(self, folder: Path, root: Path, events: _ScanEvents):
        super().__init__()
        self.folder = folder
        self.root = root
        self.events = events

    def run(self):
        try:
            rows, errors, thumbnails = read_folder(self.folder, self.root)
            self.events.finished.emit((str(self.folder), str(self.root), rows, errors, thumbnails), "")
        except Exception as exc:
            self.events.finished.emit(None, str(exc))


class QuickCatalog(QObject):
    """One scan at a time; publish a bounded page only on the GUI thread."""

    changed = Signal()
    folderChanged = Signal()
    busyChanged = Signal()
    messageChanged = Signal()
    metadataChanged = Signal()
    videoChanged = Signal()
    videoThumbnailReady = Signal(str)
    dialogChanged = Signal()

    def __init__(self, parent=None, thumbnails=None):
        super().__init__(parent)
        self._folder = ""
        self._root = ""
        self._previous_origins = []
        self._scan_navigation = ""
        self._thumbnails = thumbnails
        self._rows = []
        self._limit = PAGE_SIZE
        self._busy = False
        self._message = ""
        self._pool = QThreadPool(self)
        self._pool.setMaxThreadCount(1)
        self._events = _ScanEvents(self)
        self._events.finished.connect(self._finished)
        self._events.metadataFinished.connect(self._metadata_finished)
        self._selected = ""
        self._metadata_token = 0
        self._metadata_busy = False
        self._metadata_text = ""
        self._video = None
        self._video_generation = 0
        self._video_request = None
        self._video_pending = {}
        self._video_manual_ref = ""
        self._video_timer = QTimer(self)
        self._video_timer.setInterval(50)
        self._video_timer.timeout.connect(self._pump_video)
        self._video_message = ""
        self._dialog_busy = False
        self._template_id = 'graphite'

    def setTemplate(self, value):
        if value in ('graphite', 'cyber', 'glass'):
            self._template_id = value

    @Property(bool, notify=dialogChanged)
    def dialogBusy(self):
        return self._dialog_busy

    def _item_for_name(self, name):
        if self._thumbnails is None:
            return None
        row = next((r for r in self.files if r["name"] == name and r.get("ref")), None)
        return self._thumbnails.item(row["ref"]) if row else None

    def _run_dialog(self, action, name, names=()):
        if self._busy or self._dialog_busy:
            return
        item = self._item_for_name(name)
        if not valid_item(item):
            self._set_message("Arquivo indisponível. Atualize a pasta.")
            return
        self._dialog_busy = True
        self.dialogChanged.emit()
        self._reset_video()
        try:
            from . import quick_dialogs
            if action == "preview":
                items = []
                seen = set()
                for entry in names:
                    if not isinstance(entry, str) or entry in seen:
                        continue
                    seen.add(entry)
                    candidate = self._item_for_name(entry)
                    if candidate is not None:
                        items.append(candidate)
                quick_dialogs.open_preview(item, items, template_id=self._template_id)
                self._set_message("")
            else:
                quick_dialogs.open_restoration(item, template_id=self._template_id)
                self._set_message("Se exportou uma imagem ou projeto, atualize a pasta para exibir o novo arquivo.")
        except Exception as exc:
            self._set_message("Não foi possível abrir a janela: " + str(exc))
        finally:
            self._dialog_busy = False
            self.dialogChanged.emit()

    @Slot(str, "QVariantList")
    def openPreview(self, name, names):
        self._run_dialog("preview", name, names)

    @Slot(str)
    def openRestoration(self, name):
        self._run_dialog("restoration", name)

    @Property(bool, notify=metadataChanged)
    def metadataBusy(self):
        return self._metadata_busy

    @Property(str, notify=metadataChanged)
    def metadataText(self):
        return self._metadata_text

    @Property(str, notify=videoChanged)
    def videoMessage(self):
        return self._video_message

    def _selected_row(self):
        return next((r for r in self.files if r["name"] == self._selected and r.get("ref")), None)

    @Slot(str)
    def selectFile(self, name):
        if self._selected == name:
            return
        self._selected = name
        self._metadata_token += 1
        self._metadata_text = ""
        self.metadataChanged.emit()
        # Selection must not cancel the grid's independent thumbnail queue.
        self._video_manual_ref = ""
        self._video_message = ""
        self.videoChanged.emit()

    def _reset_video(self):
        self._video_generation += 1
        self._video_request = None
        self._video_pending.clear()
        self._video_manual_ref = ""
        self._video_timer.stop()
        self._video_message = ""
        if self._video is not None:
            self._video.reset(self._video_generation)
        self.videoChanged.emit()

    @Slot()
    def readMetadata(self):
        if self._busy or self._dialog_busy or self._metadata_busy or self._thumbnails is None:
            return
        row = self._selected_row()
        item = self._thumbnails.item(row["ref"]) if row else None
        if not valid_item(item):
            return
        self._metadata_token += 1
        self._metadata_busy = True
        self._metadata_text = "Consultando metadados..."
        self.metadataChanged.emit()
        self._pool.start(MetadataTask(self._metadata_token, item, self._events))

    @Slot(object, str)
    def _metadata_finished(self, token, report):
        self._metadata_busy = False
        if token == self._metadata_token:
            self._metadata_text = report
        self.metadataChanged.emit()

    @Slot(str, result=str)
    def requestVideoThumbnail(self, key):
        """Request only registered file references, never arbitrary QML paths."""
        if self._busy or self._dialog_busy or not key or self._thumbnails is None:
            return ""
        item = self._thumbnails.item(key)
        if not valid_item(item):
            return ""
        from .inventory import CATEGORY_BY_EXTENSION
        if CATEGORY_BY_EXTENSION.get(item[1].suffix.lower()) != "video":
            return ""
        if self._thumbnails.has_video(key):
            return "image://quickthumb/" + key
        if self._video_request is not None and self._video_request[0] == key:
            return ""
        if key not in self._video_pending:
            if len(self._video_pending) >= MAX_VIDEO_PENDING:
                self._video_pending.pop(next(iter(self._video_pending)))
            self._video_pending[key] = item
        if not self._video_timer.isActive():
            self._video_timer.start()
        return ""

    @Slot()
    def requestVideo(self):
        row = self._selected_row()
        if self._busy or self._dialog_busy or not row or row["category"] != "Vídeos":
            return
        key = row["ref"]
        self._video_manual_ref = key
        if self.requestVideoThumbnail(key):
            self._video_message = "Prévia de vídeo disponível."
            self._video_manual_ref = ""
        else:
            self._video_message = "Solicitando primeiro quadro; se o codec falhar, o ícone será mantido."
        self.videoChanged.emit()

    def _pump_video(self):
        if self._busy or self._dialog_busy:
            return
        if self._video is not None and not self._video.is_idle():
            return
        if self._video_request is not None:
            key, _ = self._video_request
            self._video_request = None
            if key == self._video_manual_ref:
                self._video_manual_ref = ""
                self._video_message = ("Prévia de vídeo disponível." if self._thumbnails.has_video(key)
                                       else "Não foi possível obter um quadro; o ícone foi mantido.")
                self.videoChanged.emit()
        if not self._video_pending:
            self._video_timer.stop()
            return
        if self._video is None:
            try:
                from .video_thumbnails import VideoThumbnailService
                self._video = VideoThumbnailService(self)
                self._video.ready.connect(self._video_ready)
                self._video.reset(self._video_generation)
            except (ImportError, RuntimeError):
                self._reset_video()
                self._video_message = "Decodificador de miniaturas indisponível."
                self.videoChanged.emit()
                return
        key = (self._video_manual_ref if self._video_manual_ref in self._video_pending
               else next(iter(self._video_pending)))
        item = self._video_pending.pop(key)
        if not valid_item(item) or self._thumbnails.item(key) != item:
            return
        if self._thumbnails.has_video(key):
            self.videoThumbnailReady.emit(key)
            return
        self._video_request = (key, item)
        _, path, identity = item
        self._video.request(str(path), identity[2], identity[3], self._video_generation)

    @Slot(str, object, object, int, object)
    def _video_ready(self, path, size, modified_ns, generation, image):
        if generation != self._video_generation or self._video_request is None:
            return
        key, item = self._video_request
        if (path, size, modified_ns) != (str(item[1]), item[2][2], item[2][3]):
            return
        if self._thumbnails.publish_video(key, item, image):
            # A QVariantList reset would recreate the whole grid for each frame.
            self.videoThumbnailReady.emit(key)

    @Slot()
    def stopVideoThumbnails(self):
        self._reset_video()

    @Property(str, notify=folderChanged)
    def folder(self):
        return self._folder

    @Property(bool, notify=folderChanged)
    def canGoUp(self):
        return bool(self._folder and self._root and (self._folder != self._root or self._previous_origins))

    @Property("QVariantList", notify=changed)
    def directories(self):
        return [row["name"] for row in self.files if row["kind"] == "PASTA"]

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
        folder = Path(url.toLocalFile()).absolute()
        self._start(folder, folder, navigation="origin")

    def _start(self, folder, root, *, navigation=""):
        if self._busy or self._dialog_busy:
            return
        self.selectFile("")
        self._reset_video()
        self._busy = True
        self.busyChanged.emit()
        self._set_message("Lendo metadados da pasta...")
        self._scan_navigation = navigation
        self._pool.start(_ScanTask(folder, root, self._events))

    @Slot(str)
    def enterFolder(self, name):
        if not self._folder or not any(row["name"] == name and row["kind"] == "PASTA" for row in self.files):
            return
        self._start(Path(self._folder) / name, Path(self._root))

    @Slot()
    def goUp(self):
        if not self.canGoUp:
            return
        if self._folder != self._root:
            self._start(Path(self._folder).parent, Path(self._root))
        elif self._previous_origins:
            folder, root = self._previous_origins[-1]
            self._start(Path(folder), Path(root), navigation="return")

    @Slot()
    def refresh(self):
        if self._folder:
            self._start(Path(self._folder), Path(self._root))

    @Slot()
    def showDemo(self):
        if self._busy:
            return
        self.selectFile("")
        self._reset_video()
        self._folder = ""
        self._root = ""
        self._previous_origins.clear()
        if self._thumbnails is not None:
            self._thumbnails.replace({})
        self._rows = []
        self._limit = PAGE_SIZE
        self._set_message("")
        self.folderChanged.emit()
        self.changed.emit()

    @Slot()
    def loadMore(self):
        if not self._busy and not self._dialog_busy and self.hasMore:
            self._limit += PAGE_SIZE
            self.changed.emit()

    @Slot(object, str)
    def _finished(self, result, error):
        if result is None:
            self._set_message("Não foi possível ler a pasta: " + error)
        else:
            previous = (self._folder, self._root)
            if self._scan_navigation == "origin" and all(previous) and previous != result[:2]:
                self._previous_origins.append(previous)
                self._previous_origins = self._previous_origins[-32:]
            elif self._scan_navigation == "return" and self._previous_origins:
                self._previous_origins.pop()
            self._folder, self._root, self._rows, errors, thumbnails = result
            if self._thumbnails is not None:
                self._thumbnails.replace(thumbnails)
            self._limit = PAGE_SIZE
            self.folderChanged.emit()
            self.changed.emit()
            self._set_message(f"Leitura parcial: {errors} erro(s)." if errors else "")
        self._scan_navigation = ""
        self._busy = False
        self.busyChanged.emit()
