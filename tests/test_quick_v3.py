"""TEST-ONLY: load the isolated visual prototype in a separate Qt process."""
import os
import subprocess
import sys
import unittest


class QuickV3Tests(unittest.TestCase):
    def test_load_and_switch_templates(self):
        code = """
from PySide6.QtGui import QGuiApplication, QImage
from PySide6.QtCore import QObject, QSettings, QUrl, QEventLoop, QTimer
from tempfile import TemporaryDirectory
from pathlib import Path
from archivia.quick import create_engine
app = QGuiApplication([])
tmp = TemporaryDirectory()
settings = QSettings(str(Path(tmp.name) / 'appearance.ini'), QSettings.Format.IniFormat)
settings.setValue('appearance/template', 'invalid')
engine = create_engine(settings)
root = engine.rootObjects()[0]
assert root.objectName() == 'archiviaQuick'
assert root.property('templateId') == 'graphite'
for name in ('cyber', 'glass', 'graphite'):
    assert root.setProperty('templateId', name)
    app.processEvents()
    assert root.property('templateId') == name
    assert settings.value('appearance/template') == name
grid = root.findChild(QObject, 'fileGrid')
assert grid.property('count') == 24
root.setProperty('selectedName', 'Fotografia 01.jpg')
assert root.property('selectedType') == 'JPG'
root.setProperty('category', 'Imagens')
app.processEvents()
assert grid.property('count') == 7
root.setProperty('category', 'Documentos')
app.processEvents()
assert root.property('selectedName') == ''
root.setProperty('category', 'Tudo')
root.setProperty('query', 'Inventário')
app.processEvents()
assert grid.property('count') == 1
folder = Path(tmp.name) / 'media'
folder.mkdir()
img = QImage(32, 24, QImage.Format.Format_RGB32)
img.fill(0xff336699)
assert img.save(str(folder / 'exemplo.jpg'))
original = (folder / 'exemplo.jpg').read_bytes()
(folder / 'manual.pdf').write_bytes(b'synthetic test')
(folder / 'nested').mkdir()
(folder / 'nested' / 'hidden.txt').write_text('not indexed')
controller = engine.rootContext().contextProperty('catalogController')
controller.openFolder(QUrl.fromLocalFile(str(folder)))
loop = QEventLoop()
controller.busyChanged.connect(loop.quit)
QTimer.singleShot(5000, loop.quit)
if controller.property('busy'):
    loop.exec()
assert not controller.property('busy')
app.processEvents()
assert controller.property('total') == 3
assert grid.property('count') == 3
assert controller.property('directories') == ['nested']
assert not controller.property('canGoUp')
assert root.property('realFolder')
assert (folder / 'exemplo.jpg').read_bytes() == original
controller.enterFolder('nested')
if controller.property('busy'):
    loop.exec()
assert controller.property('canGoUp')
assert controller.property('total') == 1
controller.goUp()
if controller.property('busy'):
    loop.exec()
assert not controller.property('canGoUp')
assert controller.property('total') == 3
controller.enterFolder('..')
assert not controller.property('busy')
controller.showDemo()
app.processEvents()
assert grid.property('count') == 24
root.setProperty('currentPage', 'Configurações')
app.processEvents()
assert not grid.property('visible')
root.close()
del engine
del settings
tmp.cleanup()
"""
        result = subprocess.run(
            [sys.executable, "-c", code],
            env={**os.environ, "QT_QPA_PLATFORM": "offscreen", "QT_QUICK_BACKEND": "software"},
            capture_output=True, text=True, timeout=45,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn("ReferenceError", result.stderr)
        self.assertNotIn("TypeError", result.stderr)
        self.assertNotIn("Binding loop", result.stderr)
        self.assertNotIn("Cannot assign", result.stderr)
        self.assertNotIn("Cannot open", result.stderr)
