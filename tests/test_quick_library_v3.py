"""TEST-ONLY: SQLite and constrained agent integration."""
import os
import subprocess
import sys
import unittest


class QuickLibraryTests(unittest.TestCase):
    def test_inventory_library_and_agent(self):
        code = """
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from PySide6.QtCore import QEventLoop, QTimer
from PySide6.QtGui import QGuiApplication
from archivia.quick import create_engine
from archivia.agent import ask_agent

app = QGuiApplication([])
with TemporaryDirectory() as temp:
    base = Path(temp)
    source = base / 'source'
    source.mkdir()
    (source / 'a.txt').write_text('original')
    (source / 'b.pdf').write_bytes(b'example')
    (source / 'nested').mkdir()
    (source / 'nested' / 'hidden.txt').write_text('excluded')
    db = base / 'v3.sqlite3'
    engine = create_engine(database=db)
    root = engine.rootObjects()[0]
    library = engine.rootContext().contextProperty('libraryController')
    def wait():
        loop = QEventLoop()
        timer = QTimer()
        timer.setSingleShot(True)
        timer.timeout.connect(loop.quit)
        library.busyChanged.connect(loop.quit)
        timer.start(8000)
        if library.busy:
            loop.exec()
        timer.stop()
        library.busyChanged.disconnect(loop.quit)
        assert not library.busy
    library.loadHistory()
    wait()
    assert not db.exists()
    library.examine(str(source))
    wait()
    assert library.canSave
    assert library.previewSummary['indexed_files'] == 2
    assert not db.exists()
    library.save(str(base))
    assert not library.busy
    (source / 'new.txt').write_text('changed')
    library.save(str(source))
    wait()
    assert not db.exists()
    library.examine(str(source))
    wait()
    library.save(str(source))
    wait()
    assert db.is_file()
    library.loadHistory()
    wait()
    assert len(library.history) == 1
    library.selectScan(library.history[0]['id'], '')
    wait()
    assert library.count == 3
    library.search('', 'documento', '.pdf')
    wait()
    assert library.count == 1
    assert library.rows[0]['relative_path'] == 'b.pdf'
    root.setProperty('currentPage', 'Biblioteca')
    app.processEvents()
    with patch('archivia.quick_library.ask_agent', return_value={'answer':'Resposta de teste','tools_used':[]}) as agent:
        library.ask('Quantos arquivos?', 'modelo')
        wait()
        assert library.answer == 'Resposta de teste'
        assert agent.call_args.kwargs['catalog_only'] is True
        assert agent.call_args.kwargs['context_scan_id'] == library.scanId
    with patch('archivia.agent._ollama_chat', side_effect=[{'tool_calls':[{'function':{'name':'planejar_consolidacao_recursiva','arguments':{}}}]},{'content':'ok'}]) as ollama, patch('archivia.agent.dispatch_tool') as dispatch:
        result = ask_agent('mova', 'modelo', db, context_scan_id=library.scanId, catalog_only=True)
        dispatch.assert_not_called()
        assert 'error' in result['tools_used'][0]['result']
        assert {t['function']['name'] for t in ollama.call_args_list[0].args[0]['tools']} == {'resumo_catalogo','buscar_arquivos_catalogo'}
    assert (source / 'a.txt').read_text() == 'original'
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
