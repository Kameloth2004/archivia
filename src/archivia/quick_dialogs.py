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
    verified_items = {(path, expected): item}
    for candidate in sequence:
        if valid_item(candidate) and candidate[0] == root:
            _, entry, identity = _verified(candidate)
            verified_sequence.append((entry, identity))
            verified_items[(entry, identity)] = candidate

    def edit_image(current_path, current_identity):
        current = verified_items.get((current_path, current_identity))
        if not valid_item(current):
            raise ValueError("Arquivo alterado ou fora da origem. Atualize a pasta.")
        open_restoration(current, template_id=template_id, parent=dialog)

    dialog = FilePreviewDialog(root, path, expected, sequence=verified_sequence, edit_image=edit_image)
    try:
        apply_dialog_theme(dialog, template_id)
        dialog.setWindowModality(Qt.WindowModality.ApplicationModal)
        dialog.showFullScreen()
        dialog.exec()
    finally:
        dialog.deleteLater()


def open_restoration(item, *, template_id='graphite', parent=None):
    _require_widgets()
    root, path, expected = _verified(item)
    if path.suffix.lower() not in IMAGE_EXTENSIONS:
        raise ValueError("A restauração aceita somente imagens compatíveis.")
    from .gui_restoration import RestorationDialog

    dialog = RestorationDialog(root, path, expected, parent=parent)
    try:
        apply_dialog_theme(dialog, template_id)
        dialog.setWindowModality(Qt.WindowModality.ApplicationModal)
        dialog.exec()
    finally:
        dialog.deleteLater()
