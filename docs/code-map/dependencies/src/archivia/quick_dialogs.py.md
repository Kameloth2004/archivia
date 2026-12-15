# src/archivia/quick_dialogs.py

## Símbolos

- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L55]
- src/archivia/quick_dialogs.py#_require_widgets [src/archivia/quick_dialogs.py:L9-L11]
- src/archivia/quick_dialogs.py#_verified [src/archivia/quick_dialogs.py:L14-L18]
- src/archivia/quick_dialogs.py#open_preview [src/archivia/quick_dialogs.py:L21-L38]
- src/archivia/quick_dialogs.py#open_restoration [src/archivia/quick_dialogs.py:L41-L54]

## Relações de saída

- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L55] --contains (extracted)--> src/archivia/quick_dialogs.py#_require_widgets [src/archivia/quick_dialogs.py:L9-L11]
- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L55] --contains (extracted)--> src/archivia/quick_dialogs.py#_verified [src/archivia/quick_dialogs.py:L14-L18]
- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L55] --contains (extracted)--> src/archivia/quick_dialogs.py#open_preview [src/archivia/quick_dialogs.py:L21-L38]
- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L55] --contains (extracted)--> src/archivia/quick_dialogs.py#open_restoration [src/archivia/quick_dialogs.py:L41-L54]
- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L55] --imports (extracted)--> .gui_restoration [referência não resolvida]
- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L55] --imports (extracted)--> .gui_viewer [referência não resolvida]
- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L55] --imports (extracted)--> .quick_theme [referência não resolvida]
- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L55] --imports (extracted)--> .quick_thumbnails [referência não resolvida]
- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L55] --imports (extracted)--> PySide6.QtCore [referência não resolvida]
- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L55] --imports (extracted)--> PySide6.QtWidgets [referência não resolvida]
- src/archivia/quick_dialogs.py#_verified [src/archivia/quick_dialogs.py:L14-L18] --calls (inferred)--> src/archivia/quick_thumbnails.py#valid_item [src/archivia/quick_thumbnails.py:L24-L36]
- src/archivia/quick_dialogs.py#open_preview [src/archivia/quick_dialogs.py:L21-L38] --calls (extracted)--> src/archivia/quick_dialogs.py#_require_widgets [src/archivia/quick_dialogs.py:L9-L11]
- src/archivia/quick_dialogs.py#open_preview [src/archivia/quick_dialogs.py:L21-L38] --calls (extracted)--> src/archivia/quick_dialogs.py#_verified [src/archivia/quick_dialogs.py:L14-L18]
- src/archivia/quick_dialogs.py#open_preview [src/archivia/quick_dialogs.py:L21-L38] --calls (inferred)--> src/archivia/gui_viewer.py#FilePreviewDialog [src/archivia/gui_viewer.py:L206-L555]
- src/archivia/quick_dialogs.py#open_preview [src/archivia/quick_dialogs.py:L21-L38] --calls (inferred)--> src/archivia/quick_theme.py#apply_dialog_theme [src/archivia/quick_theme.py:L27-L80]
- src/archivia/quick_dialogs.py#open_preview [src/archivia/quick_dialogs.py:L21-L38] --calls (inferred)--> src/archivia/quick_thumbnails.py#valid_item [src/archivia/quick_thumbnails.py:L24-L36]
- src/archivia/quick_dialogs.py#open_restoration [src/archivia/quick_dialogs.py:L41-L54] --calls (extracted)--> src/archivia/quick_dialogs.py#_require_widgets [src/archivia/quick_dialogs.py:L9-L11]
- src/archivia/quick_dialogs.py#open_restoration [src/archivia/quick_dialogs.py:L41-L54] --calls (extracted)--> src/archivia/quick_dialogs.py#_verified [src/archivia/quick_dialogs.py:L14-L18]
- src/archivia/quick_dialogs.py#open_restoration [src/archivia/quick_dialogs.py:L41-L54] --calls (inferred)--> src/archivia/gui_restoration.py#RestorationDialog [src/archivia/gui_restoration.py:L262-L2882]
- src/archivia/quick_dialogs.py#open_restoration [src/archivia/quick_dialogs.py:L41-L54] --calls (inferred)--> src/archivia/quick_theme.py#apply_dialog_theme [src/archivia/quick_theme.py:L27-L80]

## Relações de entrada

- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L55] --contains (extracted)--> src/archivia/quick_dialogs.py#_require_widgets [src/archivia/quick_dialogs.py:L9-L11]
- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L55] --contains (extracted)--> src/archivia/quick_dialogs.py#_verified [src/archivia/quick_dialogs.py:L14-L18]
- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L55] --contains (extracted)--> src/archivia/quick_dialogs.py#open_preview [src/archivia/quick_dialogs.py:L21-L38]
- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L55] --contains (extracted)--> src/archivia/quick_dialogs.py#open_restoration [src/archivia/quick_dialogs.py:L41-L54]
- src/archivia/quick_dialogs.py#open_preview [src/archivia/quick_dialogs.py:L21-L38] --calls (extracted)--> src/archivia/quick_dialogs.py#_require_widgets [src/archivia/quick_dialogs.py:L9-L11]
- src/archivia/quick_dialogs.py#open_preview [src/archivia/quick_dialogs.py:L21-L38] --calls (extracted)--> src/archivia/quick_dialogs.py#_verified [src/archivia/quick_dialogs.py:L14-L18]
- src/archivia/quick_dialogs.py#open_restoration [src/archivia/quick_dialogs.py:L41-L54] --calls (extracted)--> src/archivia/quick_dialogs.py#_require_widgets [src/archivia/quick_dialogs.py:L9-L11]
- src/archivia/quick_dialogs.py#open_restoration [src/archivia/quick_dialogs.py:L41-L54] --calls (extracted)--> src/archivia/quick_dialogs.py#_verified [src/archivia/quick_dialogs.py:L14-L18]
