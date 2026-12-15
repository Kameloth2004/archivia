# src/archivia/quick_dialogs.py

## Símbolos

- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L52]
- src/archivia/quick_dialogs.py#_require_widgets [src/archivia/quick_dialogs.py:L8-L10]
- src/archivia/quick_dialogs.py#_verified [src/archivia/quick_dialogs.py:L13-L17]
- src/archivia/quick_dialogs.py#open_preview [src/archivia/quick_dialogs.py:L20-L36]
- src/archivia/quick_dialogs.py#open_restoration [src/archivia/quick_dialogs.py:L39-L51]

## Relações de saída

- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L52] --contains (extracted)--> src/archivia/quick_dialogs.py#_require_widgets [src/archivia/quick_dialogs.py:L8-L10]
- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L52] --contains (extracted)--> src/archivia/quick_dialogs.py#_verified [src/archivia/quick_dialogs.py:L13-L17]
- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L52] --contains (extracted)--> src/archivia/quick_dialogs.py#open_preview [src/archivia/quick_dialogs.py:L20-L36]
- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L52] --contains (extracted)--> src/archivia/quick_dialogs.py#open_restoration [src/archivia/quick_dialogs.py:L39-L51]
- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L52] --imports (extracted)--> .gui_restoration [referência não resolvida]
- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L52] --imports (extracted)--> .gui_viewer [referência não resolvida]
- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L52] --imports (extracted)--> .quick_thumbnails [referência não resolvida]
- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L52] --imports (extracted)--> PySide6.QtCore [referência não resolvida]
- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L52] --imports (extracted)--> PySide6.QtWidgets [referência não resolvida]
- src/archivia/quick_dialogs.py#_verified [src/archivia/quick_dialogs.py:L13-L17] --calls (inferred)--> src/archivia/quick_thumbnails.py#valid_item [src/archivia/quick_thumbnails.py:L24-L36]
- src/archivia/quick_dialogs.py#open_preview [src/archivia/quick_dialogs.py:L20-L36] --calls (extracted)--> src/archivia/quick_dialogs.py#_require_widgets [src/archivia/quick_dialogs.py:L8-L10]
- src/archivia/quick_dialogs.py#open_preview [src/archivia/quick_dialogs.py:L20-L36] --calls (extracted)--> src/archivia/quick_dialogs.py#_verified [src/archivia/quick_dialogs.py:L13-L17]
- src/archivia/quick_dialogs.py#open_preview [src/archivia/quick_dialogs.py:L20-L36] --calls (inferred)--> src/archivia/gui_viewer.py#FilePreviewDialog [src/archivia/gui_viewer.py:L206-L555]
- src/archivia/quick_dialogs.py#open_preview [src/archivia/quick_dialogs.py:L20-L36] --calls (inferred)--> src/archivia/quick_thumbnails.py#valid_item [src/archivia/quick_thumbnails.py:L24-L36]
- src/archivia/quick_dialogs.py#open_restoration [src/archivia/quick_dialogs.py:L39-L51] --calls (extracted)--> src/archivia/quick_dialogs.py#_require_widgets [src/archivia/quick_dialogs.py:L8-L10]
- src/archivia/quick_dialogs.py#open_restoration [src/archivia/quick_dialogs.py:L39-L51] --calls (extracted)--> src/archivia/quick_dialogs.py#_verified [src/archivia/quick_dialogs.py:L13-L17]
- src/archivia/quick_dialogs.py#open_restoration [src/archivia/quick_dialogs.py:L39-L51] --calls (inferred)--> src/archivia/gui_restoration.py#RestorationDialog [src/archivia/gui_restoration.py:L262-L2882]

## Relações de entrada

- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L52] --contains (extracted)--> src/archivia/quick_dialogs.py#_require_widgets [src/archivia/quick_dialogs.py:L8-L10]
- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L52] --contains (extracted)--> src/archivia/quick_dialogs.py#_verified [src/archivia/quick_dialogs.py:L13-L17]
- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L52] --contains (extracted)--> src/archivia/quick_dialogs.py#open_preview [src/archivia/quick_dialogs.py:L20-L36]
- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L52] --contains (extracted)--> src/archivia/quick_dialogs.py#open_restoration [src/archivia/quick_dialogs.py:L39-L51]
- src/archivia/quick_dialogs.py#open_preview [src/archivia/quick_dialogs.py:L20-L36] --calls (extracted)--> src/archivia/quick_dialogs.py#_require_widgets [src/archivia/quick_dialogs.py:L8-L10]
- src/archivia/quick_dialogs.py#open_preview [src/archivia/quick_dialogs.py:L20-L36] --calls (extracted)--> src/archivia/quick_dialogs.py#_verified [src/archivia/quick_dialogs.py:L13-L17]
- src/archivia/quick_dialogs.py#open_restoration [src/archivia/quick_dialogs.py:L39-L51] --calls (extracted)--> src/archivia/quick_dialogs.py#_require_widgets [src/archivia/quick_dialogs.py:L8-L10]
- src/archivia/quick_dialogs.py#open_restoration [src/archivia/quick_dialogs.py:L39-L51] --calls (extracted)--> src/archivia/quick_dialogs.py#_verified [src/archivia/quick_dialogs.py:L13-L17]
