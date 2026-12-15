"""Single source of design tokens for QML and transitional Widgets dialogs."""
from PySide6.QtGui import QColor, QPalette

THEMES = {
    "graphite": dict(canvas="#10151d", panel="#1a242f", raised="#243440",
                     border="#344653", accent="#46d6cb", foreground="#e7eff6",
                     muted="#a6b9c8", selected="#1d444b", secondary="#6b9fe9",
                     backdrop="#17252f", highlight="#243b48", radius=7,
                     spacing=8, navigationWidth=180, tile=108, headerHeight=64),
    "cyber": dict(canvas="#071018", panel="#0b1e2b", raised="#102b38",
                  border="#21606d", accent="#43f4ea", foreground="#e0f8fa",
                  muted="#94bac5", selected="#15434b", secondary="#ffad66",
                  backdrop="#102637", highlight="#133f46", radius=3,
                  spacing=10, navigationWidth=194, tile=118, headerHeight=72),
    "glass": dict(canvas="#dceaf3", panel="#f4f9fc", raised="#e5eff6",
                  border="#b9cedb", accent="#007782", foreground="#193341",
                  muted="#4d6878", selected="#c9e7ed", secondary="#376faf",
                  backdrop="#b8d4e7", highlight="#ffffff", radius=15,
                  spacing=12, navigationWidth=198, tile=128, headerHeight=76),
}


def tokens(template_id):
    return THEMES.get(template_id, THEMES["graphite"])


def apply_dialog_theme(dialog, template_id):
    """Style this dialog only. Preserve rendering engines and canvas pixels."""
    t = tokens(template_id)
    dialog.setProperty("archiviaTemplate", template_id if template_id in THEMES else "graphite")
    palette = dialog.palette()
    roles = {
        "Window": "panel", "WindowText": "foreground", "Base": "canvas",
        "AlternateBase": "raised", "Text": "foreground", "Button": "raised",
        "ButtonText": "foreground", "Highlight": "selected",
        "HighlightedText": "foreground", "ToolTipBase": "panel",
        "ToolTipText": "foreground", "PlaceholderText": "muted",
    }
    for role, key in roles.items():
        palette.setColor(getattr(QPalette.ColorRole, role), QColor(t[key]))
    dialog.setPalette(palette)
    # Keep semantic and canvas colors in existing styles; override UI surfaces.
    dialog.setStyleSheet(dialog.styleSheet() + f"""
QDialog {{ background: {t['canvas']}; color: {t['foreground']}; font-size: 12px; }}
QWidget, QLabel {{ color: {t['foreground']}; }}
QLabel[role="section"], QLabel[role="heading"], QLabel#archiviaPreviewTitle {{ color: {t['foreground']}; font-weight: 600; }}
QLabel[role="muted"] {{ color: {t['muted']}; }}
QWidget#restorationSidebar, QWidget#restorationInspector,
QWidget#restorationScrollPage, QWidget#restorationScrollViewport,
QScrollArea#restorationScrollArea {{ background: {t['panel']}; border-radius: {t['radius']}px; }}
QPushButton, QPushButton#archiviaPreviewClose {{
 background: {t['raised']}; color: {t['foreground']}; border: 1px solid {t['border']};
 border-radius: {t['radius']}px; padding: 6px 9px; }}
QPushButton:hover, QPushButton:focus {{ border-color: {t['accent']}; background: {t['selected']}; }}
QPushButton:checked, QPushButton:pressed, QPushButton[primary="true"] {{
 background: {t['selected']}; color: {t['foreground']}; border-color: {t['accent']}; }}
QPushButton:disabled {{ color: {t['muted']}; background: {t['panel']}; border-color: {t['border']}; }}
QPushButton#archiviaPreviewClose:hover {{ background: #b73845; color: white; }}
QLineEdit, QComboBox, QSpinBox, QDoubleSpinBox, QPlainTextEdit, QTextEdit {{
 background: {t['canvas']}; color: {t['foreground']}; border: 1px solid {t['border']};
 border-radius: 5px; selection-background-color: {t['selected']}; selection-color: {t['foreground']}; }}
QComboBox QAbstractItemView, QTreeWidget {{ background: {t['panel']}; color: {t['foreground']}; selection-background-color: {t['selected']}; }}
QTreeWidget::item:selected, QTreeWidget::item:hover {{ background: {t['selected']}; color: {t['foreground']}; }}
QTabWidget::pane {{ background: {t['panel']}; border: 1px solid {t['border']}; }}
QTabBar::tab {{ background: {t['raised']}; color: {t['muted']}; padding: 7px 10px; }}
QTabBar::tab:selected {{ background: {t['selected']}; color: {t['foreground']}; border-bottom: 2px solid {t['accent']}; }}
QSlider::groove:horizontal {{ background: {t['border']}; height: 5px; }}
QSlider::sub-page:horizontal {{ background: {t['accent']}; }}
QSlider::handle:horizontal {{ background: {t['foreground']}; border: 1px solid {t['accent']}; width: 13px; margin: -5px 0; border-radius: 7px; }}
QSplitter::handle {{ background: {t['border']}; }}
QToolTip {{ background: {t['panel']}; color: {t['foreground']}; border: 1px solid {t['border']}; }}
""")
    # Numeric fields and scroll surfaces carry explicit legacy child palettes.
    # Override those only, without recoloring diagnostic charts or media views.
    from PySide6.QtWidgets import QAbstractSpinBox, QWidget
    for child in dialog.findChildren(QWidget):
        if child.objectName() in ("restorationScrollViewport", "restorationScrollPage"):
            child.setPalette(palette)
        if isinstance(child, QAbstractSpinBox):
            child.setStyleSheet(f"QAbstractSpinBox {{ background: {t['canvas']}; color: {t['foreground']}; border: 1px solid {t['border']}; border-radius: 4px; padding: 2px; }} QLineEdit {{ background: {t['canvas']}; color: {t['foreground']}; border: none; }}")
