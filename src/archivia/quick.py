"""Qt Quick workspace with an explicitly selected read-only folder."""
from pathlib import Path
import sys

TEMPLATES = ("graphite", "cyber", "glass")


def create_engine(settings=None, database=None):
    from PySide6.QtQml import QQmlApplicationEngine

    from .quick_catalog import QuickCatalog
    from .quick_library import QuickLibrary
    from .quick_organization import QuickOrganization
    from .quick_thumbnails import QuickThumbnails
    from .quick_theme import THEMES

    engine = QQmlApplicationEngine()
    engine.rootContext().setContextProperty('themeTokens', THEMES)
    thumbnails = QuickThumbnails()
    engine.addImageProvider('quickthumb', thumbnails)
    controller = QuickCatalog(engine, thumbnails)
    engine.rootContext().setContextProperty("catalogController", controller)
    library = QuickLibrary(engine, database)
    engine.rootContext().setContextProperty("libraryController", library)
    organization = QuickOrganization(engine, library.database)
    engine.rootContext().setContextProperty("organizationController", organization)
    warnings = []
    engine.warnings.connect(lambda messages: warnings.extend(m.toString() for m in messages))
    engine.load(str(Path(__file__).parent / "qml" / "Main.qml"))
    if not engine.rootObjects():
        raise RuntimeError("Não foi possível carregar a interface QML.\n" + "\n".join(warnings))
    root = engine.rootObjects()[0]
    if settings is not None:
        initial = settings.value("appearance/template", "graphite", type=str)
        root.setProperty("templateId", initial if initial in TEMPLATES else "graphite")

        def save_template():
            value = root.property("templateId")
            if value in TEMPLATES:
                settings.setValue("appearance/template", value)
                settings.sync()

        root.templateIdChanged.connect(save_template)
    def sync_dialog_theme():
        controller.setTemplate(root.property('templateId'))
    root.templateIdChanged.connect(sync_dialog_theme)
    sync_dialog_theme()
    return engine


def main():
    from PySide6.QtCore import QSettings
    from PySide6.QtWidgets import QApplication

    app = QApplication(sys.argv)
    app.setApplicationName("ArchivIA V3")
    settings = QSettings("ArchivIA", "ArchivIA V3")
    engine = create_engine(settings)
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
