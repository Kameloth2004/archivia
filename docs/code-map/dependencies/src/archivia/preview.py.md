# src/archivia/preview.py

## Símbolos

- src/archivia/preview.py [src/archivia/preview.py:L1-L54]
- src/archivia/preview.py#preview_inventory_page [src/archivia/preview.py:L13-L53]

## Relações de saída

- src/archivia/preview.py [src/archivia/preview.py:L1-L54] --contains (extracted)--> src/archivia/preview.py#preview_inventory_page [src/archivia/preview.py:L13-L53]
- src/archivia/preview.py [src/archivia/preview.py:L1-L54] --imports (extracted)--> .inventory [referência não resolvida]
- src/archivia/preview.py [src/archivia/preview.py:L1-L54] --imports (extracted)--> typing [referência não resolvida]

## Relações de entrada

- src/archivia/gui.py#ArchivIAWindow._show_preview_page [src/archivia/gui.py:L1313-L1330] --calls (inferred)--> src/archivia/preview.py#preview_inventory_page [src/archivia/preview.py:L13-L53]
- src/archivia/preview.py [src/archivia/preview.py:L1-L54] --contains (extracted)--> src/archivia/preview.py#preview_inventory_page [src/archivia/preview.py:L13-L53]
- src/archivia/quick_library.py#QuickLibrary.previewRows [src/archivia/quick_library.py:L91-L92] --calls (inferred)--> src/archivia/preview.py#preview_inventory_page [src/archivia/preview.py:L13-L53]
- tests/test_preview.py#PreviewTests.test_empty_category_and_beyond_last_page [tests/test_preview.py:L50-L61] --calls (inferred)--> src/archivia/preview.py#preview_inventory_page [src/archivia/preview.py:L13-L53]
- tests/test_preview.py#PreviewTests.test_pages_filter_and_no_files_modified [tests/test_preview.py:L10-L31] --calls (inferred)--> src/archivia/preview.py#preview_inventory_page [src/archivia/preview.py:L13-L53]
- tests/test_preview.py#PreviewTests.test_validation [tests/test_preview.py:L33-L48] --calls (inferred)--> src/archivia/preview.py#preview_inventory_page [src/archivia/preview.py:L13-L53]
