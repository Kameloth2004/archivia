"""TEST-ONLY: return from filters, subfolders and explicitly selected origins."""
import os
import subprocess
import sys
import unittest


class QuickNavigationTests(unittest.TestCase):
    def test_back_button_and_scope(self):
        code = """
from pathlib import Path
from tempfile import TemporaryDirectory
from PySide6.QtCore import QObject, QEventLoop, QTimer, QUrl
from PySide6.QtWidgets import QApplication
from archivia.quick import create_engine

app = QApplication([])
def wait_scan(controller):
    for _ in range(100):
        if not controller.busy:
            return
        loop = QEventLoop()
        QTimer.singleShot(50, loop.quit)
        loop.exec()
    assert not controller.busy, 'scan timeout'

with TemporaryDirectory() as directory:
    base = Path(directory)
    first = base / 'first'
    second = base / 'second'
    child = first / 'child'
    child.mkdir(parents=True)
    second.mkdir()
    engine = create_engine(database=base / 'catalog.sqlite3')
    window = engine.rootObjects()[0]
    controller = engine.rootContext().contextProperty('catalogController')
    button = window.findChild(QObject, 'explorerBackButton')
    controller.openFolder(QUrl.fromLocalFile(str(first)))
    wait_scan(controller)
    assert Path(controller.folder) == first
    assert not button.property('enabled')
    window.setProperty('category', 'Imagens')
    window.setProperty('query', 'test')
    app.processEvents()
    assert button.property('enabled')
    button.clicked.emit()
    assert window.property('category') == 'Tudo'
    assert window.property('query') == ''
    assert Path(controller.folder) == first
    assert not controller.busy
    controller.enterFolder('child')
    wait_scan(controller)
    assert Path(controller.folder) == child
    button.clicked.emit()
    wait_scan(controller)
    assert Path(controller.folder) == first
    assert not button.property('enabled')
    controller.openFolder(QUrl.fromLocalFile(str(second)))
    wait_scan(controller)
    assert Path(controller.folder) == second
    assert button.property('enabled')
    button.clicked.emit()
    wait_scan(controller)
    assert Path(controller.folder) == first
    assert not button.property('enabled')
    window.close()
    del engine
"""
        result = subprocess.run(
            [sys.executable, "-c", code],
            env={**os.environ, "QT_QPA_PLATFORM": "offscreen", "QT_QUICK_BACKEND": "software"},
            capture_output=True, encoding="utf-8", errors="backslashreplace", timeout=60,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn("ReferenceError", result.stderr)
        self.assertNotIn("TypeError", result.stderr)
