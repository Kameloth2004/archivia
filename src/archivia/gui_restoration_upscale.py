"""Independent full-resolution preview and export for Kandinsky upscale."""
from pathlib import Path

from PySide6.QtCore import QThread, Signal, Qt
from PySide6.QtGui import QImage
from PySide6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel,
                               QPushButton, QFileDialog, QMessageBox, QInputDialog)

from .gui_restoration_view import RestorationView
from .restoration_ai_preferences import KANDINSKY_VARIANTS
from .restoration_export import export_restored_image, FORMATS


class _ExportWorker(QThread):
    saved = Signal(str)
    failed = Signal(str)

    def __init__(self, pixels, destination, source, format_, quality, parent):
        super().__init__(parent)
        self.args = (pixels, destination)
        self.options = dict(source=source, format=format_, quality=quality)

    def run(self):
        try:
            self.saved.emit(str(export_restored_image(*self.args, **self.options)))
        except Exception as exc:
            self.failed.emit(f"{type(exc).__name__}: {str(exc)[:250]}")


class UpscaleDialog(QDialog):
    def __init__(self, pixels, metadata, source, parent=None):
        super().__init__(parent)
        self.pixels = pixels
        self.metadata = dict(metadata)
        self.source = Path(source)
        self._worker = None
        self._exported = False
        self.setWindowTitle("ArchivIA — Ampliação independente")
        self.setWindowFlags(self.windowFlags() | Qt.WindowType.WindowMinMaxButtonsHint)
        self.resize(1200, 800)
        h, w, channels = pixels.shape
        layout = QVBoxLayout(self)
        variant = KANDINSKY_VARIANTS.get(metadata.get("variant"), "")
        model = f"Kandinsky {metadata['factor']}x"
        if variant:
            model += f" · {variant}"
        layout.addWidget(QLabel(f"{model} — {w} × {h} px — {w*h/1e6:.2f} MP"))
        layout.addWidget(QLabel("Prévia independente. A sessão de restauração permanece inalterada."))
        self.view = RestorationView(self)
        import numpy as np
        array = np.ascontiguousarray(pixels)
        fmt = QImage.Format.Format_RGBA8888 if channels == 4 else QImage.Format.Format_RGB888
        image = QImage(array.data, w, h, w*channels, fmt).copy()
        if image.isNull():
            raise ValueError("Não foi possível criar a prévia ampliada.")
        self.view.set_image(image)
        layout.addWidget(self.view, 1)
        self.status = QLabel(f"Dispositivo: {metadata['device']} | Inferência: {metadata['inference_seconds']:.2f} s")
        self.status.setWordWrap(True)
        layout.addWidget(self.status)
        buttons = QHBoxLayout()
        self.export_button = QPushButton("Exportar imagem ampliada")
        self.export_button.clicked.connect(self._export)
        self.close_button = QPushButton("Voltar ao editor")
        self.close_button.clicked.connect(self.reject)
        buttons.addWidget(self.export_button)
        buttons.addStretch(1)
        buttons.addWidget(self.close_button)
        layout.addLayout(buttons)

    def _export(self):
        if self._worker is not None:
            return
        from PIL import features
        filters = {"PNG (*.png)": "PNG", "JPEG (*.jpg *.jpeg)": "JPEG",
                   "TIFF (*.tif *.tiff)": "TIFF", "Bitmap (*.bmp)": "BMP"}
        if features.check("webp"):
            filters["WebP sem perdas (*.webp)"] = "WEBP"
        dialog = QFileDialog(self, "Exportar ampliação")
        dialog.setAcceptMode(QFileDialog.AcceptMode.AcceptSave)
        dialog.setNameFilters(list(filters))
        dialog.selectNameFilter("PNG (*.png)")
        dialog.setDefaultSuffix("png")
        dialog.setDirectory(str(self.source.parent))
        dialog.selectFile(f"{self.source.stem}_kandinsky_{self.metadata['factor']}x")
        dialog.filterSelected.connect(lambda label: dialog.setDefaultSuffix(FORMATS[filters[label]][0][1:]))
        if not dialog.exec():
            return
        format_ = filters[dialog.selectedNameFilter()]
        quality = 95
        if format_ == "JPEG":
            quality, ok = QInputDialog.getInt(self, "Qualidade JPEG", "Qualidade (1–100):", 95, 1, 100)
            if not ok:
                return
        self._worker = _ExportWorker(self.pixels, dialog.selectedFiles()[0],
                                     self.source, format_, quality, self)
        self.export_button.setEnabled(False)
        self.close_button.setEnabled(False)
        self.status.setText("Exportando imagem...")
        self._worker.saved.connect(self._saved)
        self._worker.failed.connect(self._failed)
        self._worker.finished.connect(self._finished)
        self._worker.start()

    def _saved(self, path):
        self._exported = True
        self.status.setText(f"Imagem exportada: {path}")

    def _failed(self, error):
        self.status.setText(error)

    def _finished(self):
        worker, self._worker = self._worker, None
        worker.deleteLater()
        self.export_button.setEnabled(True)
        self.close_button.setEnabled(True)

    def reject(self):
        if self._worker is not None:
            return
        if not self._exported:
            if QMessageBox.question(self, "Ampliação não exportada",
                    "Voltar ao editor e descartar esta ampliação?",
                    QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                    QMessageBox.StandardButton.No) != QMessageBox.StandardButton.Yes:
                return
        super().reject()
