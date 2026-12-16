"""Integration tests with isolated temporary fixtures."""
import os
import subprocess
import sys
import unittest


class QuickBlockATests(unittest.TestCase):
    def test_catalog_and_supervised_organization(self):
        code = """
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from PySide6.QtCore import QEventLoop, QTimer, QUrl
from PySide6.QtGui import QGuiApplication
from archivia.quick import create_engine

app = QGuiApplication([])
with TemporaryDirectory() as temp:
    base = Path(temp)
    source, dest, data = (base / name for name in ('source', 'dest', 'data'))
    for path in (source, dest, data):
        path.mkdir()
    nested = source / 'nested'
    nested.mkdir()
    (source / 'a.txt').write_bytes(b'same')
    (nested / 'b.txt').write_bytes(b'same')
    (source / 'conflict.txt').write_bytes(b'new content')
    (dest / 'conflict.txt').write_bytes(b'old content')
    engine = create_engine(database=data / 'test.sqlite3')
    root = engine.rootObjects()[0]
    library = engine.rootContext().contextProperty('libraryController')
    org = engine.rootContext().contextProperty('organizationController')
    def wait(controller):
        loop = QEventLoop()
        timer = QTimer()
        timer.setSingleShot(True)
        timer.timeout.connect(loop.quit)
        controller.busyChanged.connect(loop.quit)
        timer.start(10000)
        if controller.busy:
            loop.exec()
        timer.stop()
        controller.busyChanged.disconnect(loop.quit)
        assert not controller.busy, controller.message
    library.examine(str(source), True)
    wait(library)
    assert library.previewSummary['indexed_files'] == 3
    library.save(str(source))
    wait(library)
    library.loadHistory()
    wait(library)
    library.selectScan(library.history[0]['id'], '')
    wait(library)
    library.searchAdvanced('b.txt', '', '', '2000-01-01', '2100-01-01', 'newest', 'filename')
    wait(library)
    assert library.count == 1
    library.loadOrigins()
    wait(library)
    assert library.origins['indexed_files'] == 3
    library.findDuplicates('', 100, 16, 64)
    wait(library)
    assert library.duplicates['confirmed_groups_in_sample'] == 1
    with patch('archivia.quick_library.list_models', return_value=['local-test']):
        library.discoverModels()
        wait(library)
        assert library.models == ['local-test']
    root.setProperty('currentPage', 'Organização')
    app.processEvents()
    org.prepare(str(source), QUrl.fromLocalFile(str(dest)), 'documento', True)
    wait(org)
    assert org.planSummary['proposed'] == 2, org.message
    assert org.planSummary['blocked'] == 1
    token = org.token
    org.execute(token, '', 'one', ['a.txt'], str(source))
    assert not org.busy and (source / 'a.txt').exists()
    org.execute('invalid', org.approvalPhrase, 'one', ['a.txt'], str(source))
    assert not org.busy and (source / 'a.txt').exists()
    org.execute(token, org.approvalPhrase, 'one', ['a.txt'], str(dest))
    assert not org.busy and (source / 'a.txt').exists()
    org.inspectConflict('conflict.txt')
    wait(org)
    name = org.conflict['suggested_filename']
    org.execute(token, org.approvalPhrase, 'conflict', ['conflict.txt'], str(source))
    wait(org)
    assert not (source / 'conflict.txt').exists(), org.message
    assert (dest / 'conflict.txt').read_bytes() == b'old content'
    assert (dest / name).read_bytes() == b'new content'
    assert not org.token
    org.prepare(str(source), QUrl.fromLocalFile(str(dest)), 'documento', True)
    wait(org)
    org.execute(org.token, org.approvalPhrase, 'queue', [], str(source))
    wait(org)
    assert (dest / 'a.txt').read_bytes() == b'same', org.message
    assert (dest / 'b.txt').read_bytes() == b'same'
    assert not (source / 'a.txt').exists()
    assert not (nested / 'b.txt').exists()
    org.loadHistory()
    wait(org)
    assert len(org.history) == 2
    org.inspectHistory(org.history[0]['id'])
    wait(org)
    assert 'retorno_registrado' in org.resultText
    root.close()
    del engine
"""
        result = subprocess.run(
            [sys.executable, "-c", code],
            env={**os.environ, "QT_QPA_PLATFORM": "offscreen", "QT_QUICK_BACKEND": "software"},
            # Native Qt diagnostics may use a Windows code page even in UTF-8 mode.
            # Preserve undecodable bytes as escapes instead of losing the entire pipe.
            capture_output=True, encoding="utf-8", errors="backslashreplace", timeout=90,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn("ReferenceError", result.stderr)
        self.assertNotIn("TypeError", result.stderr)
