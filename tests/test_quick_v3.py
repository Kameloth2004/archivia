"""TEST-ONLY: load the isolated visual prototype in a separate Qt process."""
import os
import subprocess
import sys
import unittest


class QuickV3Tests(unittest.TestCase):
    def test_load_and_switch_templates(self):
        code = """
from PySide6.QtGui import QGuiApplication
from PySide6.QtCore import QObject
from archivia.quick import create_engine
app = QGuiApplication([])
engine = create_engine()
root = engine.rootObjects()[0]
assert root.objectName() == 'archiviaQuick'
assert root.property('templateId') == 'graphite'
for name in ('cyber', 'glass', 'graphite'):
    assert root.setProperty('templateId', name)
    app.processEvents()
    assert root.property('templateId') == name
grid = root.findChild(QObject, 'fileGrid')
assert grid.property('count') == 12
root.setProperty('query', 'Inventário')
app.processEvents()
assert grid.property('count') == 1
root.close()
"""
        result = subprocess.run(
            [sys.executable, "-c", code],
            env={**os.environ, "QT_QPA_PLATFORM": "offscreen", "QT_QUICK_BACKEND": "software"},
            capture_output=True, text=True, timeout=45,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn("ReferenceError", result.stderr)
        self.assertNotIn("TypeError", result.stderr)
