# src/archivia/quick.py

## Símbolos

- src/archivia/quick.py [src/archivia/quick.py:L1-L58]
- src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L42]
- src/archivia/quick.py#create_engine.save_template [src/archivia/quick.py:L35-L39]
- src/archivia/quick.py#main [src/archivia/quick.py:L45-L53]

## Relações de saída

- src/archivia/quick.py [src/archivia/quick.py:L1-L58] --calls (extracted)--> src/archivia/quick.py#main [src/archivia/quick.py:L45-L53]
- src/archivia/quick.py [src/archivia/quick.py:L1-L58] --contains (extracted)--> src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L42]
- src/archivia/quick.py [src/archivia/quick.py:L1-L58] --contains (extracted)--> src/archivia/quick.py#main [src/archivia/quick.py:L45-L53]
- src/archivia/quick.py [src/archivia/quick.py:L1-L58] --imports (extracted)--> .quick_catalog [referência não resolvida]
- src/archivia/quick.py [src/archivia/quick.py:L1-L58] --imports (extracted)--> .quick_library [referência não resolvida]
- src/archivia/quick.py [src/archivia/quick.py:L1-L58] --imports (extracted)--> .quick_organization [referência não resolvida]
- src/archivia/quick.py [src/archivia/quick.py:L1-L58] --imports (extracted)--> .quick_thumbnails [referência não resolvida]
- src/archivia/quick.py [src/archivia/quick.py:L1-L58] --imports (extracted)--> PySide6.QtCore [referência não resolvida]
- src/archivia/quick.py [src/archivia/quick.py:L1-L58] --imports (extracted)--> PySide6.QtQml [referência não resolvida]
- src/archivia/quick.py [src/archivia/quick.py:L1-L58] --imports (extracted)--> PySide6.QtWidgets [referência não resolvida]
- src/archivia/quick.py [src/archivia/quick.py:L1-L58] --imports (extracted)--> pathlib [referência não resolvida]
- src/archivia/quick.py [src/archivia/quick.py:L1-L58] --imports (extracted)--> sys [referência não resolvida]
- src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L42] --calls (inferred)--> src/archivia/quick_catalog.py#QuickCatalog [src/archivia/quick_catalog.py:L114-L399]
- src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L42] --calls (inferred)--> src/archivia/quick_library.py#QuickLibrary [src/archivia/quick_library.py:L40-L307]
- src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L42] --calls (inferred)--> src/archivia/quick_organization.py#QuickOrganization [src/archivia/quick_organization.py:L19-L270]
- src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L42] --calls (inferred)--> src/archivia/quick_thumbnails.py#QuickThumbnails [src/archivia/quick_thumbnails.py:L39-L90]
- src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L42] --contains (extracted)--> src/archivia/quick.py#create_engine.save_template [src/archivia/quick.py:L35-L39]
- src/archivia/quick.py#main [src/archivia/quick.py:L45-L53] --calls (extracted)--> src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L42]

## Relações de entrada

- scripts/capture_quick_v3.py#main [scripts/capture_quick_v3.py:L14-L37] --calls (inferred)--> src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L42]
- src/archivia/quick.py [src/archivia/quick.py:L1-L58] --calls (extracted)--> src/archivia/quick.py#main [src/archivia/quick.py:L45-L53]
- src/archivia/quick.py [src/archivia/quick.py:L1-L58] --contains (extracted)--> src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L42]
- src/archivia/quick.py [src/archivia/quick.py:L1-L58] --contains (extracted)--> src/archivia/quick.py#main [src/archivia/quick.py:L45-L53]
- src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L42] --contains (extracted)--> src/archivia/quick.py#create_engine.save_template [src/archivia/quick.py:L35-L39]
- src/archivia/quick.py#main [src/archivia/quick.py:L45-L53] --calls (extracted)--> src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L42]
