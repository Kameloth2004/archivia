# src/archivia/quick.py

## Símbolos

- src/archivia/quick.py [src/archivia/quick.py:L1-L64]
- src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L48]
- src/archivia/quick.py#create_engine.save_template [src/archivia/quick.py:L37-L41]
- src/archivia/quick.py#create_engine.sync_dialog_theme [src/archivia/quick.py:L44-L45]
- src/archivia/quick.py#main [src/archivia/quick.py:L51-L59]

## Relações de saída

- src/archivia/quick.py [src/archivia/quick.py:L1-L64] --calls (extracted)--> src/archivia/quick.py#main [src/archivia/quick.py:L51-L59]
- src/archivia/quick.py [src/archivia/quick.py:L1-L64] --contains (extracted)--> src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L48]
- src/archivia/quick.py [src/archivia/quick.py:L1-L64] --contains (extracted)--> src/archivia/quick.py#main [src/archivia/quick.py:L51-L59]
- src/archivia/quick.py [src/archivia/quick.py:L1-L64] --imports (extracted)--> .quick_catalog [referência não resolvida]
- src/archivia/quick.py [src/archivia/quick.py:L1-L64] --imports (extracted)--> .quick_library [referência não resolvida]
- src/archivia/quick.py [src/archivia/quick.py:L1-L64] --imports (extracted)--> .quick_organization [referência não resolvida]
- src/archivia/quick.py [src/archivia/quick.py:L1-L64] --imports (extracted)--> .quick_theme [referência não resolvida]
- src/archivia/quick.py [src/archivia/quick.py:L1-L64] --imports (extracted)--> .quick_thumbnails [referência não resolvida]
- src/archivia/quick.py [src/archivia/quick.py:L1-L64] --imports (extracted)--> PySide6.QtCore [referência não resolvida]
- src/archivia/quick.py [src/archivia/quick.py:L1-L64] --imports (extracted)--> PySide6.QtQml [referência não resolvida]
- src/archivia/quick.py [src/archivia/quick.py:L1-L64] --imports (extracted)--> PySide6.QtWidgets [referência não resolvida]
- src/archivia/quick.py [src/archivia/quick.py:L1-L64] --imports (extracted)--> pathlib [referência não resolvida]
- src/archivia/quick.py [src/archivia/quick.py:L1-L64] --imports (extracted)--> sys [referência não resolvida]
- src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L48] --calls (extracted)--> src/archivia/quick.py#create_engine.sync_dialog_theme [src/archivia/quick.py:L44-L45]
- src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L48] --calls (inferred)--> src/archivia/quick_catalog.py#QuickCatalog [src/archivia/quick_catalog.py:L115-L470]
- src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L48] --calls (inferred)--> src/archivia/quick_library.py#QuickLibrary [src/archivia/quick_library.py:L40-L307]
- src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L48] --calls (inferred)--> src/archivia/quick_organization.py#QuickOrganization [src/archivia/quick_organization.py:L19-L270]
- src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L48] --calls (inferred)--> src/archivia/quick_thumbnails.py#QuickThumbnails [src/archivia/quick_thumbnails.py:L39-L97]
- src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L48] --contains (extracted)--> src/archivia/quick.py#create_engine.save_template [src/archivia/quick.py:L37-L41]
- src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L48] --contains (extracted)--> src/archivia/quick.py#create_engine.sync_dialog_theme [src/archivia/quick.py:L44-L45]
- src/archivia/quick.py#create_engine.sync_dialog_theme [src/archivia/quick.py:L44-L45] --calls (inferred)--> src/archivia/quick_catalog.py#QuickCatalog.setTemplate [src/archivia/quick_catalog.py:L157-L159]
- src/archivia/quick.py#main [src/archivia/quick.py:L51-L59] --calls (extracted)--> src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L48]

## Relações de entrada

- scripts/capture_quick_v3.py#main [scripts/capture_quick_v3.py:L195-L215] --calls (inferred)--> src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L48]
- src/archivia/quick.py [src/archivia/quick.py:L1-L64] --calls (extracted)--> src/archivia/quick.py#main [src/archivia/quick.py:L51-L59]
- src/archivia/quick.py [src/archivia/quick.py:L1-L64] --contains (extracted)--> src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L48]
- src/archivia/quick.py [src/archivia/quick.py:L1-L64] --contains (extracted)--> src/archivia/quick.py#main [src/archivia/quick.py:L51-L59]
- src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L48] --calls (extracted)--> src/archivia/quick.py#create_engine.sync_dialog_theme [src/archivia/quick.py:L44-L45]
- src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L48] --contains (extracted)--> src/archivia/quick.py#create_engine.save_template [src/archivia/quick.py:L37-L41]
- src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L48] --contains (extracted)--> src/archivia/quick.py#create_engine.sync_dialog_theme [src/archivia/quick.py:L44-L45]
- src/archivia/quick.py#main [src/archivia/quick.py:L51-L59] --calls (extracted)--> src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L48]
