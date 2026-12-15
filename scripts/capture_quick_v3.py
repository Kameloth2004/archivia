"""Capture the synthetic QML workspace without touching user settings or media."""
import argparse
from pathlib import Path
import sys

from PySide6.QtGui import QGuiApplication
from PySide6.QtCore import QEventLoop, QTimer
from PySide6.QtQuick import QQuickWindow
from shiboken6 import getCppPointer, wrapInstance

from archivia.quick import create_engine, TEMPLATES


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    app = QGuiApplication([sys.argv[0]])
    engine = create_engine()
    window = engine.rootObjects()[0]
    if not isinstance(window, QQuickWindow):
        window = wrapInstance(getCppPointer(window)[0], QQuickWindow)
    window.setProperty("selectedName", "Fotografia 01.jpg")
    for name in TEMPLATES:
        window.setProperty("templateId", name)
        window.setProperty("currentPage", "Explorador")
        loop = QEventLoop()
        QTimer.singleShot(350, loop.quit)
        loop.exec()
        image = window.grabWindow()
        target = args.output / (name + ".png")
        sample = image.scaled(64, 64)
        colors = {sample.pixel(x, y) for x in range(sample.width()) for y in range(sample.height())}
        if image.isNull() or len(colors) < 12 or not image.save(str(target)):
            raise RuntimeError(f"Failed to capture {name}")
        print(f"{target}: {image.width()}x{image.height()}")
        for page, suffix in (("Início", "home"), ("Configurações", "appearance")):
            window.setProperty("currentPage", page)
            loop = QEventLoop()
            QTimer.singleShot(350, loop.quit)
            loop.exec()
            shot = window.grabWindow()
            target = args.output / (name + "-" + suffix + ".png")
            if shot.isNull() or not shot.save(str(target)):
                raise RuntimeError(f"Failed to capture {name} {suffix}")
            print(f"{target}: {shot.width()}x{shot.height()}")
    window.close()


if __name__ == "__main__":
    main()
