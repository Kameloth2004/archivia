# src/archivia/cataloging.py

## Símbolos

- src/archivia/cataloging.py [src/archivia/cataloging.py:L1-L39]
- src/archivia/cataloging.py#catalog_verified_preview [src/archivia/cataloging.py:L14-L38]

## Relações de saída

- src/archivia/cataloging.py [src/archivia/cataloging.py:L1-L39] --contains (extracted)--> src/archivia/cataloging.py#catalog_verified_preview [src/archivia/cataloging.py:L14-L38]
- src/archivia/cataloging.py [src/archivia/cataloging.py:L1-L39] --imports (extracted)--> .catalog [referência não resolvida]
- src/archivia/cataloging.py [src/archivia/cataloging.py:L1-L39] --imports (extracted)--> .inventory [referência não resolvida]
- src/archivia/cataloging.py [src/archivia/cataloging.py:L1-L39] --imports (extracted)--> pathlib [referência não resolvida]
- src/archivia/cataloging.py [src/archivia/cataloging.py:L1-L39] --imports (extracted)--> typing [referência não resolvida]
- src/archivia/cataloging.py#catalog_verified_preview [src/archivia/cataloging.py:L14-L38] --calls (inferred)--> src/archivia/catalog.py#store_inventory [src/archivia/catalog.py:L41-L85]
- src/archivia/cataloging.py#catalog_verified_preview [src/archivia/cataloging.py:L14-L38] --calls (inferred)--> src/archivia/inventory.py#inventory [src/archivia/inventory.py:L44-L120]

## Relações de entrada

- src/archivia/cataloging.py [src/archivia/cataloging.py:L1-L39] --contains (extracted)--> src/archivia/cataloging.py#catalog_verified_preview [src/archivia/cataloging.py:L14-L38]
- src/archivia/gui_worker.py#QueryWorker.run [src/archivia/gui_worker.py:L81-L210] --calls (inferred)--> src/archivia/cataloging.py#catalog_verified_preview [src/archivia/cataloging.py:L14-L38]
- src/archivia/quick_library.py#QuickLibrary.save.operation [src/archivia/quick_library.py:L200-L206] --calls (inferred)--> src/archivia/cataloging.py#catalog_verified_preview [src/archivia/cataloging.py:L14-L38]
- tests/test_cataloging.py#CatalogingTests.test_added_file_rejects_without_creating_db [tests/test_cataloging.py:L38-L48] --calls (inferred)--> src/archivia/cataloging.py#catalog_verified_preview [src/archivia/cataloging.py:L14-L38]
- tests/test_cataloging.py#CatalogingTests.test_incomplete_or_invalid_preview_rejected [tests/test_cataloging.py:L50-L61] --calls (inferred)--> src/archivia/cataloging.py#catalog_verified_preview [src/archivia/cataloging.py:L14-L38]
- tests/test_cataloging.py#CatalogingTests.test_modified_file_rejects_without_creating_db [tests/test_cataloging.py:L25-L36] --calls (inferred)--> src/archivia/cataloging.py#catalog_verified_preview [src/archivia/cataloging.py:L14-L38]
- tests/test_cataloging.py#CatalogingTests.test_valid_preview_creates_snapshot_only_in_sqlite [tests/test_cataloging.py:L11-L23] --calls (inferred)--> src/archivia/cataloging.py#catalog_verified_preview [src/archivia/cataloging.py:L14-L38]
