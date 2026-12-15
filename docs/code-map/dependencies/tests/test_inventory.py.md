# tests/test_inventory.py

## Símbolos

- tests/test_inventory.py [tests/test_inventory.py:L1-L104]
- tests/test_inventory.py#InventoryTests [tests/test_inventory.py:L12-L99]
- tests/test_inventory.py#InventoryTests.test_inventory_only_reads_and_classifies_extensions [tests/test_inventory.py:L13-L33]
- tests/test_inventory.py#InventoryTests.test_junction_is_excluded_by_shared_validators [tests/test_inventory.py:L80-L99]
- tests/test_inventory.py#InventoryTests.test_nonexistent_directory_is_rejected [tests/test_inventory.py:L61-L64]
- tests/test_inventory.py#InventoryTests.test_symlink_not_followed [tests/test_inventory.py:L66-L78]
- tests/test_inventory.py#InventoryTests.test_universal_categories_and_archives_not_opened [tests/test_inventory.py:L35-L59]

## Relações de saída

- tests/test_inventory.py [tests/test_inventory.py:L1-L104] --contains (extracted)--> tests/test_inventory.py#InventoryTests [tests/test_inventory.py:L12-L99]
- tests/test_inventory.py [tests/test_inventory.py:L1-L104] --imports (extracted)--> archivia.duplicates [referência não resolvida]
- tests/test_inventory.py [tests/test_inventory.py:L1-L104] --imports (extracted)--> archivia.explorer_paths [referência não resolvida]
- tests/test_inventory.py [tests/test_inventory.py:L1-L104] --imports (extracted)--> archivia.inventory [referência não resolvida]
- tests/test_inventory.py [tests/test_inventory.py:L1-L104] --imports (extracted)--> archivia.planner [referência não resolvida]
- tests/test_inventory.py [tests/test_inventory.py:L1-L104] --imports (extracted)--> pathlib [referência não resolvida]
- tests/test_inventory.py [tests/test_inventory.py:L1-L104] --imports (extracted)--> support [referência não resolvida]
- tests/test_inventory.py [tests/test_inventory.py:L1-L104] --imports (extracted)--> unittest [referência não resolvida]
- tests/test_inventory.py [tests/test_inventory.py:L1-L104] --imports (extracted)--> unittest.mock [referência não resolvida]
- tests/test_inventory.py#InventoryTests [tests/test_inventory.py:L12-L99] --contains (extracted)--> tests/test_inventory.py#InventoryTests.test_inventory_only_reads_and_classifies_extensions [tests/test_inventory.py:L13-L33]
- tests/test_inventory.py#InventoryTests [tests/test_inventory.py:L12-L99] --contains (extracted)--> tests/test_inventory.py#InventoryTests.test_junction_is_excluded_by_shared_validators [tests/test_inventory.py:L80-L99]
- tests/test_inventory.py#InventoryTests [tests/test_inventory.py:L12-L99] --contains (extracted)--> tests/test_inventory.py#InventoryTests.test_nonexistent_directory_is_rejected [tests/test_inventory.py:L61-L64]
- tests/test_inventory.py#InventoryTests [tests/test_inventory.py:L12-L99] --contains (extracted)--> tests/test_inventory.py#InventoryTests.test_symlink_not_followed [tests/test_inventory.py:L66-L78]
- tests/test_inventory.py#InventoryTests [tests/test_inventory.py:L12-L99] --contains (extracted)--> tests/test_inventory.py#InventoryTests.test_universal_categories_and_archives_not_opened [tests/test_inventory.py:L35-L59]
- tests/test_inventory.py#InventoryTests.test_inventory_only_reads_and_classifies_extensions [tests/test_inventory.py:L13-L33] --calls (inferred)--> src/archivia/inventory.py#inventory [src/archivia/inventory.py:L44-L120]
- tests/test_inventory.py#InventoryTests.test_inventory_only_reads_and_classifies_extensions [tests/test_inventory.py:L13-L33] --calls (inferred)--> tests/support.py#temporary_test_directory [tests/support.py:L17-L21]
- tests/test_inventory.py#InventoryTests.test_junction_is_excluded_by_shared_validators [tests/test_inventory.py:L80-L99] --calls (inferred)--> src/archivia/duplicates.py#_is_symlink_component [src/archivia/duplicates.py:L23-L25]
- tests/test_inventory.py#InventoryTests.test_junction_is_excluded_by_shared_validators [tests/test_inventory.py:L80-L99] --calls (inferred)--> src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L28-L52]
- tests/test_inventory.py#InventoryTests.test_junction_is_excluded_by_shared_validators [tests/test_inventory.py:L80-L99] --calls (inferred)--> src/archivia/inventory.py#inventory [src/archivia/inventory.py:L44-L120]
- tests/test_inventory.py#InventoryTests.test_junction_is_excluded_by_shared_validators [tests/test_inventory.py:L80-L99] --calls (inferred)--> src/archivia/planner.py#_contains_symlink [src/archivia/planner.py:L19-L22]
- tests/test_inventory.py#InventoryTests.test_junction_is_excluded_by_shared_validators [tests/test_inventory.py:L80-L99] --calls (inferred)--> tests/support.py#temporary_test_directory [tests/support.py:L17-L21]
- tests/test_inventory.py#InventoryTests.test_nonexistent_directory_is_rejected [tests/test_inventory.py:L61-L64] --calls (inferred)--> src/archivia/inventory.py#inventory [src/archivia/inventory.py:L44-L120]
- tests/test_inventory.py#InventoryTests.test_nonexistent_directory_is_rejected [tests/test_inventory.py:L61-L64] --calls (inferred)--> tests/support.py#temporary_test_directory [tests/support.py:L17-L21]
- tests/test_inventory.py#InventoryTests.test_symlink_not_followed [tests/test_inventory.py:L66-L78] --calls (inferred)--> src/archivia/inventory.py#inventory [src/archivia/inventory.py:L44-L120]
- tests/test_inventory.py#InventoryTests.test_symlink_not_followed [tests/test_inventory.py:L66-L78] --calls (inferred)--> tests/support.py#temporary_test_directory [tests/support.py:L17-L21]
- tests/test_inventory.py#InventoryTests.test_universal_categories_and_archives_not_opened [tests/test_inventory.py:L35-L59] --calls (inferred)--> src/archivia/inventory.py#inventory [src/archivia/inventory.py:L44-L120]
- tests/test_inventory.py#InventoryTests.test_universal_categories_and_archives_not_opened [tests/test_inventory.py:L35-L59] --calls (inferred)--> tests/support.py#temporary_test_directory [tests/support.py:L17-L21]

## Relações de entrada

- tests/test_inventory.py [tests/test_inventory.py:L1-L104] --contains (extracted)--> tests/test_inventory.py#InventoryTests [tests/test_inventory.py:L12-L99]
- tests/test_inventory.py#InventoryTests [tests/test_inventory.py:L12-L99] --contains (extracted)--> tests/test_inventory.py#InventoryTests.test_inventory_only_reads_and_classifies_extensions [tests/test_inventory.py:L13-L33]
- tests/test_inventory.py#InventoryTests [tests/test_inventory.py:L12-L99] --contains (extracted)--> tests/test_inventory.py#InventoryTests.test_junction_is_excluded_by_shared_validators [tests/test_inventory.py:L80-L99]
- tests/test_inventory.py#InventoryTests [tests/test_inventory.py:L12-L99] --contains (extracted)--> tests/test_inventory.py#InventoryTests.test_nonexistent_directory_is_rejected [tests/test_inventory.py:L61-L64]
- tests/test_inventory.py#InventoryTests [tests/test_inventory.py:L12-L99] --contains (extracted)--> tests/test_inventory.py#InventoryTests.test_symlink_not_followed [tests/test_inventory.py:L66-L78]
- tests/test_inventory.py#InventoryTests [tests/test_inventory.py:L12-L99] --contains (extracted)--> tests/test_inventory.py#InventoryTests.test_universal_categories_and_archives_not_opened [tests/test_inventory.py:L35-L59]
