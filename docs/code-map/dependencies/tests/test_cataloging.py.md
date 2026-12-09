# tests/test_cataloging.py

## Símbolos

- tests/test_cataloging.py [tests/test_cataloging.py:L1-L66]
- tests/test_cataloging.py#CatalogingTests [tests/test_cataloging.py:L10-L61]
- tests/test_cataloging.py#CatalogingTests.test_added_file_rejects_without_creating_db [tests/test_cataloging.py:L38-L48]
- tests/test_cataloging.py#CatalogingTests.test_incomplete_or_invalid_preview_rejected [tests/test_cataloging.py:L50-L61]
- tests/test_cataloging.py#CatalogingTests.test_modified_file_rejects_without_creating_db [tests/test_cataloging.py:L25-L36]
- tests/test_cataloging.py#CatalogingTests.test_valid_preview_creates_snapshot_only_in_sqlite [tests/test_cataloging.py:L11-L23]

## Relações de saída

- tests/test_cataloging.py [tests/test_cataloging.py:L1-L66] --contains (extracted)--> tests/test_cataloging.py#CatalogingTests [tests/test_cataloging.py:L10-L61]
- tests/test_cataloging.py [tests/test_cataloging.py:L1-L66] --imports (extracted)--> archivia.catalog [referência não resolvida]
- tests/test_cataloging.py [tests/test_cataloging.py:L1-L66] --imports (extracted)--> archivia.cataloging [referência não resolvida]
- tests/test_cataloging.py [tests/test_cataloging.py:L1-L66] --imports (extracted)--> archivia.inventory [referência não resolvida]
- tests/test_cataloging.py [tests/test_cataloging.py:L1-L66] --imports (extracted)--> support [referência não resolvida]
- tests/test_cataloging.py [tests/test_cataloging.py:L1-L66] --imports (extracted)--> unittest [referência não resolvida]
- tests/test_cataloging.py#CatalogingTests [tests/test_cataloging.py:L10-L61] --contains (extracted)--> tests/test_cataloging.py#CatalogingTests.test_added_file_rejects_without_creating_db [tests/test_cataloging.py:L38-L48]
- tests/test_cataloging.py#CatalogingTests [tests/test_cataloging.py:L10-L61] --contains (extracted)--> tests/test_cataloging.py#CatalogingTests.test_incomplete_or_invalid_preview_rejected [tests/test_cataloging.py:L50-L61]
- tests/test_cataloging.py#CatalogingTests [tests/test_cataloging.py:L10-L61] --contains (extracted)--> tests/test_cataloging.py#CatalogingTests.test_modified_file_rejects_without_creating_db [tests/test_cataloging.py:L25-L36]
- tests/test_cataloging.py#CatalogingTests [tests/test_cataloging.py:L10-L61] --contains (extracted)--> tests/test_cataloging.py#CatalogingTests.test_valid_preview_creates_snapshot_only_in_sqlite [tests/test_cataloging.py:L11-L23]
- tests/test_cataloging.py#CatalogingTests.test_added_file_rejects_without_creating_db [tests/test_cataloging.py:L38-L48] --calls (inferred)--> src/archivia/cataloging.py#catalog_verified_preview [src/archivia/cataloging.py:L14-L38]
- tests/test_cataloging.py#CatalogingTests.test_added_file_rejects_without_creating_db [tests/test_cataloging.py:L38-L48] --calls (inferred)--> src/archivia/inventory.py#inventory [src/archivia/inventory.py:L42-L115]
- tests/test_cataloging.py#CatalogingTests.test_added_file_rejects_without_creating_db [tests/test_cataloging.py:L38-L48] --calls (inferred)--> tests/support.py#temporary_test_directory [tests/support.py:L17-L21]
- tests/test_cataloging.py#CatalogingTests.test_incomplete_or_invalid_preview_rejected [tests/test_cataloging.py:L50-L61] --calls (inferred)--> src/archivia/cataloging.py#catalog_verified_preview [src/archivia/cataloging.py:L14-L38]
- tests/test_cataloging.py#CatalogingTests.test_incomplete_or_invalid_preview_rejected [tests/test_cataloging.py:L50-L61] --calls (inferred)--> src/archivia/inventory.py#inventory [src/archivia/inventory.py:L42-L115]
- tests/test_cataloging.py#CatalogingTests.test_incomplete_or_invalid_preview_rejected [tests/test_cataloging.py:L50-L61] --calls (inferred)--> tests/support.py#temporary_test_directory [tests/support.py:L17-L21]
- tests/test_cataloging.py#CatalogingTests.test_modified_file_rejects_without_creating_db [tests/test_cataloging.py:L25-L36] --calls (inferred)--> src/archivia/cataloging.py#catalog_verified_preview [src/archivia/cataloging.py:L14-L38]
- tests/test_cataloging.py#CatalogingTests.test_modified_file_rejects_without_creating_db [tests/test_cataloging.py:L25-L36] --calls (inferred)--> src/archivia/inventory.py#inventory [src/archivia/inventory.py:L42-L115]
- tests/test_cataloging.py#CatalogingTests.test_modified_file_rejects_without_creating_db [tests/test_cataloging.py:L25-L36] --calls (inferred)--> tests/support.py#temporary_test_directory [tests/support.py:L17-L21]
- tests/test_cataloging.py#CatalogingTests.test_valid_preview_creates_snapshot_only_in_sqlite [tests/test_cataloging.py:L11-L23] --calls (inferred)--> src/archivia/catalog.py#catalog_summary [src/archivia/catalog.py:L165-L209]
- tests/test_cataloging.py#CatalogingTests.test_valid_preview_creates_snapshot_only_in_sqlite [tests/test_cataloging.py:L11-L23] --calls (inferred)--> src/archivia/cataloging.py#catalog_verified_preview [src/archivia/cataloging.py:L14-L38]
- tests/test_cataloging.py#CatalogingTests.test_valid_preview_creates_snapshot_only_in_sqlite [tests/test_cataloging.py:L11-L23] --calls (inferred)--> src/archivia/inventory.py#inventory [src/archivia/inventory.py:L42-L115]
- tests/test_cataloging.py#CatalogingTests.test_valid_preview_creates_snapshot_only_in_sqlite [tests/test_cataloging.py:L11-L23] --calls (inferred)--> tests/support.py#temporary_test_directory [tests/support.py:L17-L21]

## Relações de entrada

- tests/test_cataloging.py [tests/test_cataloging.py:L1-L66] --contains (extracted)--> tests/test_cataloging.py#CatalogingTests [tests/test_cataloging.py:L10-L61]
- tests/test_cataloging.py#CatalogingTests [tests/test_cataloging.py:L10-L61] --contains (extracted)--> tests/test_cataloging.py#CatalogingTests.test_added_file_rejects_without_creating_db [tests/test_cataloging.py:L38-L48]
- tests/test_cataloging.py#CatalogingTests [tests/test_cataloging.py:L10-L61] --contains (extracted)--> tests/test_cataloging.py#CatalogingTests.test_incomplete_or_invalid_preview_rejected [tests/test_cataloging.py:L50-L61]
- tests/test_cataloging.py#CatalogingTests [tests/test_cataloging.py:L10-L61] --contains (extracted)--> tests/test_cataloging.py#CatalogingTests.test_modified_file_rejects_without_creating_db [tests/test_cataloging.py:L25-L36]
- tests/test_cataloging.py#CatalogingTests [tests/test_cataloging.py:L10-L61] --contains (extracted)--> tests/test_cataloging.py#CatalogingTests.test_valid_preview_creates_snapshot_only_in_sqlite [tests/test_cataloging.py:L11-L23]
