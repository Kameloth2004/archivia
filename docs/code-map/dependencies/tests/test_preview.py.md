# tests/test_preview.py

## Símbolos

- tests/test_preview.py [tests/test_preview.py:L1-L66]
- tests/test_preview.py#PreviewTests [tests/test_preview.py:L9-L61]
- tests/test_preview.py#PreviewTests.test_empty_category_and_beyond_last_page [tests/test_preview.py:L50-L61]
- tests/test_preview.py#PreviewTests.test_pages_filter_and_no_files_modified [tests/test_preview.py:L10-L31]
- tests/test_preview.py#PreviewTests.test_validation [tests/test_preview.py:L33-L48]

## Relações de saída

- tests/test_preview.py [tests/test_preview.py:L1-L66] --contains (extracted)--> tests/test_preview.py#PreviewTests [tests/test_preview.py:L9-L61]
- tests/test_preview.py [tests/test_preview.py:L1-L66] --imports (extracted)--> archivia.inventory [referência não resolvida]
- tests/test_preview.py [tests/test_preview.py:L1-L66] --imports (extracted)--> archivia.preview [referência não resolvida]
- tests/test_preview.py [tests/test_preview.py:L1-L66] --imports (extracted)--> support [referência não resolvida]
- tests/test_preview.py [tests/test_preview.py:L1-L66] --imports (extracted)--> unittest [referência não resolvida]
- tests/test_preview.py#PreviewTests [tests/test_preview.py:L9-L61] --contains (extracted)--> tests/test_preview.py#PreviewTests.test_empty_category_and_beyond_last_page [tests/test_preview.py:L50-L61]
- tests/test_preview.py#PreviewTests [tests/test_preview.py:L9-L61] --contains (extracted)--> tests/test_preview.py#PreviewTests.test_pages_filter_and_no_files_modified [tests/test_preview.py:L10-L31]
- tests/test_preview.py#PreviewTests [tests/test_preview.py:L9-L61] --contains (extracted)--> tests/test_preview.py#PreviewTests.test_validation [tests/test_preview.py:L33-L48]
- tests/test_preview.py#PreviewTests.test_empty_category_and_beyond_last_page [tests/test_preview.py:L50-L61] --calls (inferred)--> src/archivia/inventory.py#inventory [src/archivia/inventory.py:L42-L115]
- tests/test_preview.py#PreviewTests.test_empty_category_and_beyond_last_page [tests/test_preview.py:L50-L61] --calls (inferred)--> src/archivia/preview.py#preview_inventory_page [src/archivia/preview.py:L13-L53]
- tests/test_preview.py#PreviewTests.test_empty_category_and_beyond_last_page [tests/test_preview.py:L50-L61] --calls (inferred)--> tests/support.py#temporary_test_directory [tests/support.py:L17-L21]
- tests/test_preview.py#PreviewTests.test_pages_filter_and_no_files_modified [tests/test_preview.py:L10-L31] --calls (inferred)--> src/archivia/inventory.py#inventory [src/archivia/inventory.py:L42-L115]
- tests/test_preview.py#PreviewTests.test_pages_filter_and_no_files_modified [tests/test_preview.py:L10-L31] --calls (inferred)--> src/archivia/preview.py#preview_inventory_page [src/archivia/preview.py:L13-L53]
- tests/test_preview.py#PreviewTests.test_pages_filter_and_no_files_modified [tests/test_preview.py:L10-L31] --calls (inferred)--> tests/support.py#temporary_test_directory [tests/support.py:L17-L21]
- tests/test_preview.py#PreviewTests.test_validation [tests/test_preview.py:L33-L48] --calls (inferred)--> src/archivia/inventory.py#inventory [src/archivia/inventory.py:L42-L115]
- tests/test_preview.py#PreviewTests.test_validation [tests/test_preview.py:L33-L48] --calls (inferred)--> src/archivia/preview.py#preview_inventory_page [src/archivia/preview.py:L13-L53]
- tests/test_preview.py#PreviewTests.test_validation [tests/test_preview.py:L33-L48] --calls (inferred)--> tests/support.py#temporary_test_directory [tests/support.py:L17-L21]

## Relações de entrada

- tests/test_preview.py [tests/test_preview.py:L1-L66] --contains (extracted)--> tests/test_preview.py#PreviewTests [tests/test_preview.py:L9-L61]
- tests/test_preview.py#PreviewTests [tests/test_preview.py:L9-L61] --contains (extracted)--> tests/test_preview.py#PreviewTests.test_empty_category_and_beyond_last_page [tests/test_preview.py:L50-L61]
- tests/test_preview.py#PreviewTests [tests/test_preview.py:L9-L61] --contains (extracted)--> tests/test_preview.py#PreviewTests.test_pages_filter_and_no_files_modified [tests/test_preview.py:L10-L31]
- tests/test_preview.py#PreviewTests [tests/test_preview.py:L9-L61] --contains (extracted)--> tests/test_preview.py#PreviewTests.test_validation [tests/test_preview.py:L33-L48]
