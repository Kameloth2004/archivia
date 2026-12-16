"""TEST-ONLY: exercise the QML-to-Widgets bridge in a separate process."""
import os
import subprocess
import sys
import unittest


class QuickDialogTests(unittest.TestCase):
    def test_preview_and_restoration_dispatch(self):
        code = """
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from PySide6.QtWidgets import QApplication, QDialog
from PySide6.QtCore import QUrl, QEventLoop, QTimer, QObject
from PySide6.QtGui import QImage
from archivia.quick import create_engine
from archivia import quick_dialogs

app = QApplication([])
with TemporaryDirectory() as temp:
    folder = Path(temp)
    picture = folder / 'test.png'
    image = QImage(32, 24, QImage.Format.Format_RGB32)
    image.fill(0xff335577)
    assert image.save(str(picture))
    original = picture.read_bytes()
    (folder / 'notes.txt').write_text('test')
    engine = create_engine()
    root = engine.rootObjects()[0]
    controller = engine.rootContext().contextProperty('catalogController')
    loop = QEventLoop()
    timeout = QTimer()
    timeout.setSingleShot(True)
    timeout.timeout.connect(loop.quit)
    controller.busyChanged.connect(loop.quit)
    controller.openFolder(QUrl.fromLocalFile(str(folder)))
    timeout.start(5000)
    if controller.busy:
        loop.exec()
    timeout.stop()
    assert not controller.busy
    root.setProperty('selectedName', 'test.png')
    app.processEvents()
    assert root.findChild(QObject, 'openPreviewButton').property('visible')
    assert root.findChild(QObject, 'openRestorationButton').property('visible')
    with patch('archivia.quick_dialogs.open_preview') as preview:
        controller.openPreview('test.png', ['notes.txt', 'test.png', '../outside', 'test.png'])
        item, sequence = preview.call_args.args
        assert preview.call_args.kwargs['template_id'] == 'graphite'
        assert item[1] == picture
        assert [entry[1].name for entry in sequence] == ['notes.txt', 'test.png']
        assert not controller.dialogBusy
        controller.openPreview('../outside', [])
        assert preview.call_count == 1
    root.setProperty('templateId', 'glass')
    app.processEvents()
    with patch('archivia.quick_dialogs.open_restoration') as restoration:
        controller.openRestoration('test.png')
        assert restoration.call_args.args[0][1] == picture
        assert restoration.call_args.kwargs['template_id'] == 'glass'
        assert not controller.dialogBusy
    with patch('archivia.gui_viewer.FilePreviewDialog') as factory, patch('archivia.quick_dialogs.apply_dialog_theme') as style:
        quick_dialogs.open_preview(item, sequence, template_id='cyber')
        style.assert_called_once_with(factory.return_value, 'cyber')
        assert factory.call_args.args[:2] == (folder, picture)
        factory.return_value.exec.assert_called_once()
        factory.return_value.deleteLater.assert_called_once()
        edit = factory.call_args.kwargs['edit_image']
        with patch('archivia.quick_dialogs.open_restoration') as nested:
            edit(picture, (item[2][2], item[2][3]))
            nested.assert_called_once_with(item, template_id='cyber', parent=factory.return_value)
            try:
                edit(folder / 'unregistered.png', (0, 0))
                raise AssertionError('unregistered image accepted')
            except ValueError:
                pass
    with patch('archivia.gui_restoration.RestorationDialog') as factory, patch('archivia.quick_dialogs.apply_dialog_theme') as style:
        quick_dialogs.open_restoration(item, template_id='glass')
        style.assert_called_once_with(factory.return_value, 'glass')
        assert factory.call_args.args[:2] == (folder, picture)
        factory.return_value.exec.assert_called_once()
        factory.return_value.deleteLater.assert_called_once()
        try:
            quick_dialogs.open_restoration(sequence[0])
            raise AssertionError('non-image accepted')
        except ValueError:
            pass
    from archivia.gui_viewer import FilePreviewDialog
    with patch.object(FilePreviewDialog, '_submit_image'):
        viewer = FilePreviewDialog(folder, picture, (item[2][2], item[2][3]),
                                   sequence=[(picture, (item[2][2], item[2][3])),
                                             (sequence[0][1], (sequence[0][2][2], sequence[0][2][3]))],
                                   edit_image=lambda path, identity: edited.append((path, identity)))
        edited = []
        assert not viewer.edit_image_button.isHidden()
        assert not viewer.edit_image_button.isEnabled()
        viewer._image_loaded_result(viewer._generation, {'image': image, 'original': (32, 24)})
        assert viewer.edit_image_button.isEnabled()
        viewer.edit_image_button.click()
        assert edited == [(picture, (item[2][2], item[2][3]))]
        viewer._next_file()
        assert viewer.edit_image_button.isHidden()
        assert not viewer.edit_image_button.isEnabled()
        viewer.reject()
    assert picture.read_bytes() == original
    picture.write_bytes(b'changed')
    with patch('archivia.quick_dialogs.open_preview') as preview:
        controller.openPreview('test.png', ['test.png'])
        preview.assert_not_called()
    root.close()
    del engine
"""
        result = subprocess.run(
            [sys.executable, "-c", code],
            env={**os.environ, "QT_QPA_PLATFORM": "offscreen", "QT_QUICK_BACKEND": "software"},
            # Native Qt diagnostics may use a Windows code page even in UTF-8 mode.
            # Preserve undecodable bytes as escapes instead of losing the entire pipe.
            capture_output=True, encoding="utf-8", errors="backslashreplace", timeout=60,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn("ReferenceError", result.stderr)
        self.assertNotIn("TypeError", result.stderr)
