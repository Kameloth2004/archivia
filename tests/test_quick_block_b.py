"""Visual contract tests without personal files or external models."""
import os
import subprocess
import sys
import unittest


class QuickBlockBTests(unittest.TestCase):
    def test_theme_layout_and_widget_style(self):
        code = """
from PySide6.QtCore import QObject
from PySide6.QtWidgets import QApplication, QDialog, QPushButton
from archivia.quick import create_engine
from archivia.quick_theme import THEMES, apply_dialog_theme
app = QApplication([])
engine = create_engine()
root = engine.rootObjects()[0]
grid = root.findChild(QObject, 'fileGrid')
assert grid.property('count') == 24
for theme in THEMES:
    root.setProperty('templateId', theme)
    app.processEvents()
    assert root.property('templateId') == theme
    for page in ('Início', 'Configurações', 'Explorador'):
        root.setProperty('currentPage', page)
        app.processEvents()
        assert root.findChild(QObject, 'homePage').property('visible') == (page == 'Início')
    dialog = QDialog()
    QPushButton('Test', dialog)
    apply_dialog_theme(dialog, theme)
    assert dialog.property('archiviaTemplate') == theme
    assert THEMES[theme]['accent'] in dialog.styleSheet()
    dialog.close()
root.setProperty('currentPage', 'Explorador')
root.setProperty('denseList', True)
app.processEvents()
assert grid.property('cellHeight') == 56
assert grid.property('count') == 24
root.setProperty('inspectorEnabled', False)
app.processEvents()
assert not root.findChild(QObject, 'inspectorPanel').property('visible')
root.setProperty('width', 1050)
app.processEvents()
assert root.property('compactNavigation')
assert not root.findChild(QObject, 'folderPanel').property('visible')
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
