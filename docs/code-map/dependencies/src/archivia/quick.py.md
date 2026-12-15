# src/archivia/quick.py

## Símbolos

- src/archivia/quick.py [src/archivia/quick.py:L1-L52]
- src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L36]
- src/archivia/quick.py#create_engine.save_template [src/archivia/quick.py:L29-L33]
- src/archivia/quick.py#main [src/archivia/quick.py:L39-L47]

## Relações de saída

- src/archivia/quick.py [src/archivia/quick.py:L1-L52] --calls (extracted)--> src/archivia/quick.py#main [src/archivia/quick.py:L39-L47]
- src/archivia/quick.py [src/archivia/quick.py:L1-L52] --contains (extracted)--> src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L36]
- src/archivia/quick.py [src/archivia/quick.py:L1-L52] --contains (extracted)--> src/archivia/quick.py#main [src/archivia/quick.py:L39-L47]
- src/archivia/quick.py [src/archivia/quick.py:L1-L52] --imports (extracted)--> .quick_catalog [referência não resolvida]
- src/archivia/quick.py [src/archivia/quick.py:L1-L52] --imports (extracted)--> .quick_thumbnails [referência não resolvida]
- src/archivia/quick.py [src/archivia/quick.py:L1-L52] --imports (extracted)--> PySide6.QtCore [referência não resolvida]
- src/archivia/quick.py [src/archivia/quick.py:L1-L52] --imports (extracted)--> PySide6.QtQml [referência não resolvida]
- src/archivia/quick.py [src/archivia/quick.py:L1-L52] --imports (extracted)--> PySide6.QtWidgets [referência não resolvida]
- src/archivia/quick.py [src/archivia/quick.py:L1-L52] --imports (extracted)--> pathlib [referência não resolvida]
- src/archivia/quick.py [src/archivia/quick.py:L1-L52] --imports (extracted)--> sys [referência não resolvida]
- src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L36] --calls (inferred)--> src/archivia/quick_catalog.py#QuickCatalog [src/archivia/quick_catalog.py:L114-L399]
- src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L36] --calls (inferred)--> src/archivia/quick_thumbnails.py#QuickThumbnails [src/archivia/quick_thumbnails.py:L39-L90]
- src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L36] --contains (extracted)--> src/archivia/quick.py#create_engine.save_template [src/archivia/quick.py:L29-L33]
- src/archivia/quick.py#main [src/archivia/quick.py:L39-L47] --calls (extracted)--> src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L36]

## Relações de entrada

- scripts/capture_quick_v3.py#main [scripts/capture_quick_v3.py:L14-L37] --calls (inferred)--> src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L36]
- src/archivia/quick.py [src/archivia/quick.py:L1-L52] --calls (extracted)--> src/archivia/quick.py#main [src/archivia/quick.py:L39-L47]
- src/archivia/quick.py [src/archivia/quick.py:L1-L52] --contains (extracted)--> src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L36]
- src/archivia/quick.py [src/archivia/quick.py:L1-L52] --contains (extracted)--> src/archivia/quick.py#main [src/archivia/quick.py:L39-L47]
- src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L36] --contains (extracted)--> src/archivia/quick.py#create_engine.save_template [src/archivia/quick.py:L29-L33]
- src/archivia/quick.py#main [src/archivia/quick.py:L39-L47] --calls (extracted)--> src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L36]
