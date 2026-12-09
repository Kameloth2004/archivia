# src/archivia/gui_sidebar.py

## Símbolos

- src/archivia/gui_sidebar.py [src/archivia/gui_sidebar.py:L1-L60]
- src/archivia/gui_sidebar.py#NavigationSidebar [src/archivia/gui_sidebar.py:L12-L59]
- src/archivia/gui_sidebar.py#NavigationSidebar.__init__ [src/archivia/gui_sidebar.py:L15-L47]
- src/archivia/gui_sidebar.py#NavigationSidebar._select_tab [src/archivia/gui_sidebar.py:L49-L54]
- src/archivia/gui_sidebar.py#NavigationSidebar._sync_current_tab [src/archivia/gui_sidebar.py:L56-L59]

## Relações de saída

- src/archivia/gui_sidebar.py [src/archivia/gui_sidebar.py:L1-L60] --contains (extracted)--> src/archivia/gui_sidebar.py#NavigationSidebar [src/archivia/gui_sidebar.py:L12-L59]
- src/archivia/gui_sidebar.py [src/archivia/gui_sidebar.py:L1-L60] --imports (extracted)--> PySide6.QtCore [referência não resolvida]
- src/archivia/gui_sidebar.py [src/archivia/gui_sidebar.py:L1-L60] --imports (extracted)--> PySide6.QtWidgets [referência não resolvida]
- src/archivia/gui_sidebar.py#NavigationSidebar [src/archivia/gui_sidebar.py:L12-L59] --contains (extracted)--> src/archivia/gui_sidebar.py#NavigationSidebar.__init__ [src/archivia/gui_sidebar.py:L15-L47]
- src/archivia/gui_sidebar.py#NavigationSidebar [src/archivia/gui_sidebar.py:L12-L59] --contains (extracted)--> src/archivia/gui_sidebar.py#NavigationSidebar._select_tab [src/archivia/gui_sidebar.py:L49-L54]
- src/archivia/gui_sidebar.py#NavigationSidebar [src/archivia/gui_sidebar.py:L12-L59] --contains (extracted)--> src/archivia/gui_sidebar.py#NavigationSidebar._sync_current_tab [src/archivia/gui_sidebar.py:L56-L59]
- src/archivia/gui_sidebar.py#NavigationSidebar [src/archivia/gui_sidebar.py:L12-L59] --extends (inferred)--> QFrame [referência não resolvida]
- src/archivia/gui_sidebar.py#NavigationSidebar.__init__ [src/archivia/gui_sidebar.py:L15-L47] --calls (extracted)--> src/archivia/gui_sidebar.py#NavigationSidebar._select_tab [src/archivia/gui_sidebar.py:L49-L54]
- src/archivia/gui_sidebar.py#NavigationSidebar.__init__ [src/archivia/gui_sidebar.py:L15-L47] --calls (extracted)--> src/archivia/gui_sidebar.py#NavigationSidebar._sync_current_tab [src/archivia/gui_sidebar.py:L56-L59]
- src/archivia/gui_sidebar.py#NavigationSidebar._select_tab [src/archivia/gui_sidebar.py:L49-L54] --calls (extracted)--> src/archivia/gui_sidebar.py#NavigationSidebar._sync_current_tab [src/archivia/gui_sidebar.py:L56-L59]

## Relações de entrada

- src/archivia/gui.py#ArchivIAWindow.__init__ [src/archivia/gui.py:L54-L1064] --calls (inferred)--> src/archivia/gui_sidebar.py#NavigationSidebar [src/archivia/gui_sidebar.py:L12-L59]
- src/archivia/gui_sidebar.py [src/archivia/gui_sidebar.py:L1-L60] --contains (extracted)--> src/archivia/gui_sidebar.py#NavigationSidebar [src/archivia/gui_sidebar.py:L12-L59]
- src/archivia/gui_sidebar.py#NavigationSidebar [src/archivia/gui_sidebar.py:L12-L59] --contains (extracted)--> src/archivia/gui_sidebar.py#NavigationSidebar.__init__ [src/archivia/gui_sidebar.py:L15-L47]
- src/archivia/gui_sidebar.py#NavigationSidebar [src/archivia/gui_sidebar.py:L12-L59] --contains (extracted)--> src/archivia/gui_sidebar.py#NavigationSidebar._select_tab [src/archivia/gui_sidebar.py:L49-L54]
- src/archivia/gui_sidebar.py#NavigationSidebar [src/archivia/gui_sidebar.py:L12-L59] --contains (extracted)--> src/archivia/gui_sidebar.py#NavigationSidebar._sync_current_tab [src/archivia/gui_sidebar.py:L56-L59]
- src/archivia/gui_sidebar.py#NavigationSidebar.__init__ [src/archivia/gui_sidebar.py:L15-L47] --calls (extracted)--> src/archivia/gui_sidebar.py#NavigationSidebar._select_tab [src/archivia/gui_sidebar.py:L49-L54]
- src/archivia/gui_sidebar.py#NavigationSidebar.__init__ [src/archivia/gui_sidebar.py:L15-L47] --calls (extracted)--> src/archivia/gui_sidebar.py#NavigationSidebar._sync_current_tab [src/archivia/gui_sidebar.py:L56-L59]
- src/archivia/gui_sidebar.py#NavigationSidebar._select_tab [src/archivia/gui_sidebar.py:L49-L54] --calls (extracted)--> src/archivia/gui_sidebar.py#NavigationSidebar._sync_current_tab [src/archivia/gui_sidebar.py:L56-L59]
