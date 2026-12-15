"""Transitional bridge: reuse the V2 viewer and restoration dialogs in QML."""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication

from .quick_thumbnails import IMAGE_EXTENSIONS, valid_item
from .quick_theme import apply_dialog_theme


def _require_widgets():
    if not isinstance(QApplication.instance(), QApplication):
        raise RuntimeError("Esta ação exige a aplicação desktop ArchivIA V3.")


def _verified(item):
    if not valid_item(item):
        raise ValueError("Arquivo alterado ou fora da origem. Atualize a pasta.")
    root, path, identity = item
    return root, path, (identity[2], identity[3])


def open_preview(item, sequence, *, template_id='graphite'):
    _require_widgets()
    root, path, expected = _verified(item)
    from .gui_viewer import FilePreviewDialog

    verified_sequence = []
    for candidate in sequence:
        if valid_item(candidate) and candidate[0] == root:
            _, entry, identity = _verified(candidate)
            verified_sequence.append((entry, identity))
    dialog = FilePreviewDialog(root, path, expected, sequence=verified_sequence)
    try:
        apply_dialog_theme(dialog, template_id)
        dialog.setWindowModality(Qt.WindowModality.ApplicationModal)
        dialog.showFullScreen()
        dialog.exec()
    finally:
        dialog.deleteLater()


def open_restoration(item, *, template_id='graphite'):
    _require_widgets()
    root, path, expected = _verified(item)
    if path.suffix.lower() not in IMAGE_EXTENSIONS:
        raise ValueError("A restauração aceita somente imagens compatíveis.")
    from .gui_restoration import RestorationDialog

    dialog = RestorationDialog(root, path, expected)
    try:
        apply_dialog_theme(dialog, template_id)
        dialog.setWindowModality(Qt.WindowModality.ApplicationModal)
        dialog.exec()
    finally:
        dialog.deleteLater()
