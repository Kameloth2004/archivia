"""Isolated Qt Quick visual prototype; no access to user files."""
from pathlib import Path
import sys


def create_engine():
    from PySide6.QtQml import QQmlApplicationEngine
    engine = QQmlApplicationEngine()
    engine.load(str(Path(__file__).parent / "qml" / "Main.qml"))
    if not engine.rootObjects():
        raise RuntimeError("Não foi possível carregar a interface QML.")
    return engine


def main():
    from PySide6.QtGui import QGuiApplication
    app = QGuiApplication(sys.argv)
    app.setApplicationName("ArchivIA V3 Prototype")
    engine = create_engine()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
