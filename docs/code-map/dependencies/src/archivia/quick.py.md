# src/archivia/quick.py

## Símbolos

- src/archivia/quick.py [src/archivia/quick.py:L1-L49]
- src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L33]
- src/archivia/quick.py#create_engine.save_template [src/archivia/quick.py:L26-L30]
- src/archivia/quick.py#main [src/archivia/quick.py:L36-L44]

## Relações de saída

- src/archivia/quick.py [src/archivia/quick.py:L1-L49] --calls (extracted)--> src/archivia/quick.py#main [src/archivia/quick.py:L36-L44]
- src/archivia/quick.py [src/archivia/quick.py:L1-L49] --contains (extracted)--> src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L33]
- src/archivia/quick.py [src/archivia/quick.py:L1-L49] --contains (extracted)--> src/archivia/quick.py#main [src/archivia/quick.py:L36-L44]
- src/archivia/quick.py [src/archivia/quick.py:L1-L49] --imports (extracted)--> .quick_catalog [referência não resolvida]
- src/archivia/quick.py [src/archivia/quick.py:L1-L49] --imports (extracted)--> PySide6.QtCore [referência não resolvida]
- src/archivia/quick.py [src/archivia/quick.py:L1-L49] --imports (extracted)--> PySide6.QtGui [referência não resolvida]
- src/archivia/quick.py [src/archivia/quick.py:L1-L49] --imports (extracted)--> PySide6.QtQml [referência não resolvida]
- src/archivia/quick.py [src/archivia/quick.py:L1-L49] --imports (extracted)--> pathlib [referência não resolvida]
- src/archivia/quick.py [src/archivia/quick.py:L1-L49] --imports (extracted)--> sys [referência não resolvida]
- src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L33] --calls (inferred)--> src/archivia/quick_catalog.py#QuickCatalog [src/archivia/quick_catalog.py:L78-L167]
- src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L33] --contains (extracted)--> src/archivia/quick.py#create_engine.save_template [src/archivia/quick.py:L26-L30]
- src/archivia/quick.py#main [src/archivia/quick.py:L36-L44] --calls (extracted)--> src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L33]

## Relações de entrada

- scripts/capture_quick_v3.py#main [scripts/capture_quick_v3.py:L14-L37] --calls (inferred)--> src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L33]
- src/archivia/quick.py [src/archivia/quick.py:L1-L49] --calls (extracted)--> src/archivia/quick.py#main [src/archivia/quick.py:L36-L44]
- src/archivia/quick.py [src/archivia/quick.py:L1-L49] --contains (extracted)--> src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L33]
- src/archivia/quick.py [src/archivia/quick.py:L1-L49] --contains (extracted)--> src/archivia/quick.py#main [src/archivia/quick.py:L36-L44]
- src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L33] --contains (extracted)--> src/archivia/quick.py#create_engine.save_template [src/archivia/quick.py:L26-L30]
- src/archivia/quick.py#main [src/archivia/quick.py:L36-L44] --calls (extracted)--> src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L33]
