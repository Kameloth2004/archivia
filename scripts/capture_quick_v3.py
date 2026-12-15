"""Capture QML workspace; fail if real Qt Quick text cannot be rendered."""
import argparse
import os
from pathlib import Path
import sys

from PySide6.QtGui import QGuiApplication, QFont, QFontDatabase, QFontInfo, QFontMetrics
from PySide6.QtCore import QObject, QEventLoop, QTimer, QUrl
from PySide6.QtQml import QQmlComponent
from PySide6.QtQuick import QQuickWindow
from shiboken6 import getCppPointer, wrapInstance

from archivia.quick import create_engine, TEMPLATES

SAMPLE = "ArchivIA V3 — Organização, Áudio, Vídeos, çãé"


def prepare_font_environment():
    """Resolve installed fonts before initializing an offscreen Qt backend."""
    if os.environ.get("QT_QPA_PLATFORM", "").split(":")[0] != "offscreen":
        return None
    if sys.platform.startswith("linux"):
        import subprocess
        match = subprocess.run(
            ["fc-match", "-f", "%{file}", "DejaVu Sans:style=Book"],
            check=True, capture_output=True, text=True, timeout=10,
        ).stdout.strip()
        if not match or not Path(match).is_file():
            raise RuntimeError("Fontconfig did not resolve the required face")
        os.environ.setdefault("QT_QPA_FONTDIR", str(Path(match).parent))
        return None
    if sys.platform != "win32":
        return None
    system = os.environ.get("WINDIR") or os.environ.get("SystemRoot")
    if not system:
        raise RuntimeError("Windows system directory unavailable")
    directory = Path(system) / "Fonts"
    if not directory.is_dir():
        raise RuntimeError("Windows system fonts unavailable")
    os.environ.setdefault("QT_QPA_FONTDIR", str(directory))
    return directory


def supports_sample(font):
    metrics = QFontMetrics(font)
    return all(metrics.inFont(char) for char in SAMPLE if not char.isspace())


def configure_fonts(app, directory):
    if directory is not None:
        # Register installed system fonts in this process only; never copy or
        # upload font files, and do not modify the user's font installation.
        for name in ("arial.ttf", "arialbd.ttf", "segoeui.ttf", "segoeuib.ttf"):
            path = directory / name
            if path.is_file():
                QFontDatabase.addApplicationFont(str(path))
    if sys.platform.startswith("linux"):
        # Resolve real installed faces rather than generic font aliases.
        # Both Linux capture backends use the installed physical faces.
        import subprocess
        from PySide6.QtGui import QRawFont
        families = []
        for pattern in ("DejaVu Sans:style=Book", "DejaVu Sans:style=Bold"):
            match = subprocess.run(
                ["fc-match", "-f", "%{file}", pattern],
                check=True, capture_output=True, text=True, timeout=10,
            ).stdout.strip()
            if not match or not Path(match).is_file():
                raise RuntimeError("Fontconfig did not resolve the required face")
            raw = QRawFont(match, 34.0)
            if not raw.isValid():
                raise RuntimeError("Installed font face could not be opened")
            missing = sorted({f"U+{ord(c):04X}" for c in SAMPLE if not c.isspace() and not raw.supportsCharacter(ord(c))})
            if missing:
                raise RuntimeError(f"Installed font face lacks glyphs: {missing}")
            font_id = QFontDatabase.addApplicationFont(match)
            names = QFontDatabase.applicationFontFamilies(font_id) if font_id >= 0 else []
            if not names:
                raise RuntimeError("Could not register installed Linux font")
            families.extend(names)
        font = QFont(families[0])
        if app.font().pointSizeF() > 0:
            font.setPointSizeF(app.font().pointSizeF())
        app.setFont(font)
        print("Capture font:", QFontInfo(font).family(), "| platform:", app.platformName())
        print("Physical font coverage verified; Qt Quick glyph probe remains mandatory")
        return
    available = {family.casefold(): family for family in QFontDatabase.families()}
    candidates = ["DejaVu Sans", "Liberation Sans", "Noto Sans", app.font().family()] if sys.platform.startswith("linux") else [app.font().family(), "Arial", "Segoe UI", "DejaVu Sans", "Liberation Sans", "Noto Sans"]
    for candidate in candidates:
        family = available.get(candidate.casefold())
        if family is None:
            continue
        font = QFont(app.font())
        font.setFamily(family)
        bold = QFont(font)
        bold.setBold(True)
        if supports_sample(font) and supports_sample(bold):
            app.setFont(font)
            print("Capture font:", QFontInfo(font).family(), "| platform:", app.platformName())
            return
    raise RuntimeError("No usable font for Latin and Portuguese characters")


def quick_window(obj):
    return obj if isinstance(obj, QQuickWindow) else wrapInstance(getCppPointer(obj)[0], QQuickWindow)


def settle():
    loop = QEventLoop()
    QTimer.singleShot(350, loop.quit)
    loop.exec()


def glyph_mask(image, index):
    """Normalize glyph position to distinguish shapes, not just placement."""
    points = []
    for y in range(8, 88):
        for x in range(index * 80 + 5, (index + 1) * 80 - 5):
            if image.pixelColor(x, y).red() > 150:
                points.append((x, y))
    if len(points) < 15:
        raise RuntimeError("Qt Quick text glyph is missing or blank")
    left = min(x for x, _ in points)
    top = min(y for _, y in points)
    return frozenset((x-left, y-top) for x, y in points)


def verify_quick_text(engine, font):
    # Use the actual workspace title font in the same Qt Quick renderer.
    font = QFont(font)
    font.setPixelSize(34)
    if not supports_sample(font):
        missing = sorted({f"U+{ord(c):04X}" for c in SAMPLE if not c.isspace() and not QFontMetrics(font).inFont(c)})
        print("Workspace font metrics report missing glyphs:", missing)
        if not sys.platform.startswith("linux"):
            raise RuntimeError("Workspace font lacks required glyphs")
        # Linux has already checked the physical normal/bold faces. The
        # actual scene graph rasterization below is the decisive test.
    component = QQmlComponent(engine)
    component.setData(b"""
import QtQuick
import QtQuick.Window
Window {
    id: probe
    width: 800; height: 96; color: "black"; visible: true
    property font probeFont
    Repeater {
        model: ["A", "B", "\\u00c1", "\\u00e7", "\\u00e3", "\\u00e9", "\\u00ed", "\\u00f3", "\\u00f5", "\\u2014"]
        delegate: Text {
            required property int index
            required property string modelData
            x: index * 80 + 12; y: 12
            text: modelData
            color: "white"
            font: probe.probeFont
        }
    }
}
""", QUrl())
    obj = component.createWithInitialProperties({"probeFont": font})
    if obj is None:
        raise RuntimeError(component.errorString())
    window = quick_window(obj)
    try:
        settle()
        image = window.grabWindow()
        if image.isNull():
            raise RuntimeError("Qt Quick glyph probe failed to capture")
        # Coordinates are logical; normalize the image in high DPI environments.
        if image.width() != 800 or image.height() != 96:
            image = image.scaled(800, 96)
        masks = [glyph_mask(image, i) for i in range(10)]
        if len(set(masks)) != len(masks):
            raise RuntimeError("Qt Quick rendered identical glyphs (possible missing-font boxes)")
        print("Qt Quick glyph probe: 10 distinct visible glyphs, including Portuguese accents")
    finally:
        window.close()
        obj.deleteLater()
        settle()


def save_capture(window, target):
    settle()
    image = window.grabWindow()
    if image.isNull():
        raise RuntimeError(f"Empty capture: {target.name}")
    sample = image.scaled(64, 64)
    colors = {sample.pixel(x, y) for x in range(sample.width()) for y in range(sample.height())}
    if len(colors) < 12 or not image.save(str(target)):
        raise RuntimeError(f"Invalid capture: {target.name}")
    print(f"{target}: {image.width()}x{image.height()}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    directory = prepare_font_environment()
    app = QGuiApplication([sys.argv[0]])
    configure_fonts(app, directory)
    engine = create_engine()
    window = quick_window(engine.rootObjects()[0])
    title = window.findChild(QObject, "workspaceTitle")
    if title is None:
        raise RuntimeError("Workspace title not found")
    verify_quick_text(engine, title.property("font"))
    window.setProperty("selectedName", "Fotografia 01.jpg")
    for name in TEMPLATES:
        window.setProperty("templateId", name)
        for page, suffix in (("Explorador", ""), ("Início", "-home"), ("Configurações", "-appearance")):
            window.setProperty("currentPage", page)
            save_capture(window, args.output / (name + suffix + ".png"))
    window.close()


if __name__ == "__main__":
    main()
