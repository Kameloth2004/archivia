"""Isolated Qt Quick visual prototype; no access to user media."""
from pathlib import Path
import sys

TEMPLATES = ("graphite", "cyber", "glass")


def create_engine(settings=None):
    from PySide6.QtQml import QQmlApplicationEngine

    engine = QQmlApplicationEngine()
    engine.load(str(Path(__file__).parent / "qml" / "Main.qml"))
    if not engine.rootObjects():
        raise RuntimeError("Não foi possível carregar a interface QML.")
    if settings is not None:
        root = engine.rootObjects()[0]
        initial = settings.value("appearance/template", "graphite", type=str)
        root.setProperty("templateId", initial if initial in TEMPLATES else "graphite")

        def save_template():
            value = root.property("templateId")
            if value in TEMPLATES:
                settings.setValue("appearance/template", value)
                settings.sync()

        root.templateIdChanged.connect(save_template)
    return engine


def main():
    from PySide6.QtCore import QSettings
    from PySide6.QtGui import QGuiApplication

    app = QGuiApplication(sys.argv)
    app.setApplicationName("ArchivIA V3")
    settings = QSettings("ArchivIA", "ArchivIA V3")
    engine = create_engine(settings)
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
