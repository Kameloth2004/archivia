# src/archivia/quick_theme.py

## Símbolos

- src/archivia/quick_theme.py [src/archivia/quick_theme.py:L1-L81]
- src/archivia/quick_theme.py#apply_dialog_theme [src/archivia/quick_theme.py:L27-L80]
- src/archivia/quick_theme.py#tokens [src/archivia/quick_theme.py:L23-L24]

## Relações de saída

- src/archivia/quick_theme.py [src/archivia/quick_theme.py:L1-L81] --contains (extracted)--> src/archivia/quick_theme.py#apply_dialog_theme [src/archivia/quick_theme.py:L27-L80]
- src/archivia/quick_theme.py [src/archivia/quick_theme.py:L1-L81] --contains (extracted)--> src/archivia/quick_theme.py#tokens [src/archivia/quick_theme.py:L23-L24]
- src/archivia/quick_theme.py [src/archivia/quick_theme.py:L1-L81] --imports (extracted)--> PySide6.QtGui [referência não resolvida]
- src/archivia/quick_theme.py [src/archivia/quick_theme.py:L1-L81] --imports (extracted)--> PySide6.QtWidgets [referência não resolvida]
- src/archivia/quick_theme.py#apply_dialog_theme [src/archivia/quick_theme.py:L27-L80] --calls (extracted)--> src/archivia/quick_theme.py#tokens [src/archivia/quick_theme.py:L23-L24]

## Relações de entrada

- src/archivia/quick_dialogs.py#open_preview [src/archivia/quick_dialogs.py:L21-L47] --calls (inferred)--> src/archivia/quick_theme.py#apply_dialog_theme [src/archivia/quick_theme.py:L27-L80]
- src/archivia/quick_dialogs.py#open_restoration [src/archivia/quick_dialogs.py:L50-L63] --calls (inferred)--> src/archivia/quick_theme.py#apply_dialog_theme [src/archivia/quick_theme.py:L27-L80]
- src/archivia/quick_theme.py [src/archivia/quick_theme.py:L1-L81] --contains (extracted)--> src/archivia/quick_theme.py#apply_dialog_theme [src/archivia/quick_theme.py:L27-L80]
- src/archivia/quick_theme.py [src/archivia/quick_theme.py:L1-L81] --contains (extracted)--> src/archivia/quick_theme.py#tokens [src/archivia/quick_theme.py:L23-L24]
- src/archivia/quick_theme.py#apply_dialog_theme [src/archivia/quick_theme.py:L27-L80] --calls (extracted)--> src/archivia/quick_theme.py#tokens [src/archivia/quick_theme.py:L23-L24]
