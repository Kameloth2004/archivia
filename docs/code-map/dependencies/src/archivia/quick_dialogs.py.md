# src/archivia/quick_dialogs.py

## Símbolos

- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L64]
- src/archivia/quick_dialogs.py#_require_widgets [src/archivia/quick_dialogs.py:L9-L11]
- src/archivia/quick_dialogs.py#_verified [src/archivia/quick_dialogs.py:L14-L18]
- src/archivia/quick_dialogs.py#open_preview [src/archivia/quick_dialogs.py:L21-L47]
- src/archivia/quick_dialogs.py#open_preview.edit_image [src/archivia/quick_dialogs.py:L34-L38]
- src/archivia/quick_dialogs.py#open_restoration [src/archivia/quick_dialogs.py:L50-L63]

## Relações de saída

- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L64] --contains (extracted)--> src/archivia/quick_dialogs.py#_require_widgets [src/archivia/quick_dialogs.py:L9-L11]
- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L64] --contains (extracted)--> src/archivia/quick_dialogs.py#_verified [src/archivia/quick_dialogs.py:L14-L18]
- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L64] --contains (extracted)--> src/archivia/quick_dialogs.py#open_preview [src/archivia/quick_dialogs.py:L21-L47]
- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L64] --contains (extracted)--> src/archivia/quick_dialogs.py#open_restoration [src/archivia/quick_dialogs.py:L50-L63]
- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L64] --imports (extracted)--> .gui_restoration [referência não resolvida]
- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L64] --imports (extracted)--> .gui_viewer [referência não resolvida]
- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L64] --imports (extracted)--> .quick_theme [referência não resolvida]
- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L64] --imports (extracted)--> .quick_thumbnails [referência não resolvida]
- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L64] --imports (extracted)--> PySide6.QtCore [referência não resolvida]
- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L64] --imports (extracted)--> PySide6.QtWidgets [referência não resolvida]
- src/archivia/quick_dialogs.py#_verified [src/archivia/quick_dialogs.py:L14-L18] --calls (inferred)--> src/archivia/quick_thumbnails.py#valid_item [src/archivia/quick_thumbnails.py:L24-L36]
- src/archivia/quick_dialogs.py#open_preview [src/archivia/quick_dialogs.py:L21-L47] --calls (extracted)--> src/archivia/quick_dialogs.py#_require_widgets [src/archivia/quick_dialogs.py:L9-L11]
- src/archivia/quick_dialogs.py#open_preview [src/archivia/quick_dialogs.py:L21-L47] --calls (extracted)--> src/archivia/quick_dialogs.py#_verified [src/archivia/quick_dialogs.py:L14-L18]
- src/archivia/quick_dialogs.py#open_preview [src/archivia/quick_dialogs.py:L21-L47] --calls (inferred)--> src/archivia/gui_viewer.py#FilePreviewDialog [src/archivia/gui_viewer.py:L206-L575]
- src/archivia/quick_dialogs.py#open_preview [src/archivia/quick_dialogs.py:L21-L47] --calls (inferred)--> src/archivia/quick_theme.py#apply_dialog_theme [src/archivia/quick_theme.py:L27-L80]
- src/archivia/quick_dialogs.py#open_preview [src/archivia/quick_dialogs.py:L21-L47] --calls (inferred)--> src/archivia/quick_thumbnails.py#valid_item [src/archivia/quick_thumbnails.py:L24-L36]
- src/archivia/quick_dialogs.py#open_preview [src/archivia/quick_dialogs.py:L21-L47] --contains (extracted)--> src/archivia/quick_dialogs.py#open_preview.edit_image [src/archivia/quick_dialogs.py:L34-L38]
- src/archivia/quick_dialogs.py#open_preview.edit_image [src/archivia/quick_dialogs.py:L34-L38] --calls (extracted)--> src/archivia/quick_dialogs.py#open_restoration [src/archivia/quick_dialogs.py:L50-L63]
- src/archivia/quick_dialogs.py#open_preview.edit_image [src/archivia/quick_dialogs.py:L34-L38] --calls (inferred)--> src/archivia/quick_thumbnails.py#valid_item [src/archivia/quick_thumbnails.py:L24-L36]
- src/archivia/quick_dialogs.py#open_restoration [src/archivia/quick_dialogs.py:L50-L63] --calls (extracted)--> src/archivia/quick_dialogs.py#_require_widgets [src/archivia/quick_dialogs.py:L9-L11]
- src/archivia/quick_dialogs.py#open_restoration [src/archivia/quick_dialogs.py:L50-L63] --calls (extracted)--> src/archivia/quick_dialogs.py#_verified [src/archivia/quick_dialogs.py:L14-L18]
- src/archivia/quick_dialogs.py#open_restoration [src/archivia/quick_dialogs.py:L50-L63] --calls (inferred)--> src/archivia/gui_restoration.py#RestorationDialog [src/archivia/gui_restoration.py:L262-L2882]
- src/archivia/quick_dialogs.py#open_restoration [src/archivia/quick_dialogs.py:L50-L63] --calls (inferred)--> src/archivia/quick_theme.py#apply_dialog_theme [src/archivia/quick_theme.py:L27-L80]

## Relações de entrada

- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L64] --contains (extracted)--> src/archivia/quick_dialogs.py#_require_widgets [src/archivia/quick_dialogs.py:L9-L11]
- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L64] --contains (extracted)--> src/archivia/quick_dialogs.py#_verified [src/archivia/quick_dialogs.py:L14-L18]
- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L64] --contains (extracted)--> src/archivia/quick_dialogs.py#open_preview [src/archivia/quick_dialogs.py:L21-L47]
- src/archivia/quick_dialogs.py [src/archivia/quick_dialogs.py:L1-L64] --contains (extracted)--> src/archivia/quick_dialogs.py#open_restoration [src/archivia/quick_dialogs.py:L50-L63]
- src/archivia/quick_dialogs.py#open_preview [src/archivia/quick_dialogs.py:L21-L47] --calls (extracted)--> src/archivia/quick_dialogs.py#_require_widgets [src/archivia/quick_dialogs.py:L9-L11]
- src/archivia/quick_dialogs.py#open_preview [src/archivia/quick_dialogs.py:L21-L47] --calls (extracted)--> src/archivia/quick_dialogs.py#_verified [src/archivia/quick_dialogs.py:L14-L18]
- src/archivia/quick_dialogs.py#open_preview [src/archivia/quick_dialogs.py:L21-L47] --contains (extracted)--> src/archivia/quick_dialogs.py#open_preview.edit_image [src/archivia/quick_dialogs.py:L34-L38]
- src/archivia/quick_dialogs.py#open_preview.edit_image [src/archivia/quick_dialogs.py:L34-L38] --calls (extracted)--> src/archivia/quick_dialogs.py#open_restoration [src/archivia/quick_dialogs.py:L50-L63]
- src/archivia/quick_dialogs.py#open_restoration [src/archivia/quick_dialogs.py:L50-L63] --calls (extracted)--> src/archivia/quick_dialogs.py#_require_widgets [src/archivia/quick_dialogs.py:L9-L11]
- src/archivia/quick_dialogs.py#open_restoration [src/archivia/quick_dialogs.py:L50-L63] --calls (extracted)--> src/archivia/quick_dialogs.py#_verified [src/archivia/quick_dialogs.py:L14-L18]
