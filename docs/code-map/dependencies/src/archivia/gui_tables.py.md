# src/archivia/gui_tables.py

## Símbolos

- src/archivia/gui_tables.py [src/archivia/gui_tables.py:L1-L49]
- src/archivia/gui_tables.py#fill_table [src/archivia/gui_tables.py:L13-L48]

## Relações de saída

- src/archivia/gui_tables.py [src/archivia/gui_tables.py:L1-L49] --contains (extracted)--> src/archivia/gui_tables.py#fill_table [src/archivia/gui_tables.py:L13-L48]
- src/archivia/gui_tables.py [src/archivia/gui_tables.py:L1-L49] --imports (extracted)--> PySide6.QtCore [referência não resolvida]
- src/archivia/gui_tables.py [src/archivia/gui_tables.py:L1-L49] --imports (extracted)--> PySide6.QtWidgets [referência não resolvida]
- src/archivia/gui_tables.py [src/archivia/gui_tables.py:L1-L49] --imports (extracted)--> collections.abc [referência não resolvida]

## Relações de entrada

- src/archivia/gui.py#ArchivIAWindow._render_result [src/archivia/gui.py:L2221-L2637] --calls (inferred)--> src/archivia/gui_tables.py#fill_table [src/archivia/gui_tables.py:L13-L48]
- src/archivia/gui.py#ArchivIAWindow._show_preview_page [src/archivia/gui.py:L1313-L1330] --calls (inferred)--> src/archivia/gui_tables.py#fill_table [src/archivia/gui_tables.py:L13-L48]
- src/archivia/gui_tables.py [src/archivia/gui_tables.py:L1-L49] --contains (extracted)--> src/archivia/gui_tables.py#fill_table [src/archivia/gui_tables.py:L13-L48]
