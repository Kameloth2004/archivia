# tests/test_inventory.py

## Símbolos

- tests/test_inventory.py [tests/test_inventory.py:L1-L82]
- tests/test_inventory.py#InventoryTests [tests/test_inventory.py:L11-L77]
- tests/test_inventory.py#InventoryTests.test_inventory_only_reads_and_classifies_extensions [tests/test_inventory.py:L12-L32]
- tests/test_inventory.py#InventoryTests.test_nonexistent_directory_is_rejected [tests/test_inventory.py:L60-L63]
- tests/test_inventory.py#InventoryTests.test_symlink_not_followed [tests/test_inventory.py:L65-L77]
- tests/test_inventory.py#InventoryTests.test_universal_categories_and_archives_not_opened [tests/test_inventory.py:L34-L58]

## Relações de saída

- tests/test_inventory.py [tests/test_inventory.py:L1-L82] --contains (extracted)--> tests/test_inventory.py#InventoryTests [tests/test_inventory.py:L11-L77]
- tests/test_inventory.py [tests/test_inventory.py:L1-L82] --imports (extracted)--> archivia.inventory [referência não resolvida]
- tests/test_inventory.py [tests/test_inventory.py:L1-L82] --imports (extracted)--> pathlib [referência não resolvida]
- tests/test_inventory.py [tests/test_inventory.py:L1-L82] --imports (extracted)--> support [referência não resolvida]
- tests/test_inventory.py [tests/test_inventory.py:L1-L82] --imports (extracted)--> unittest [referência não resolvida]
- tests/test_inventory.py#InventoryTests [tests/test_inventory.py:L11-L77] --contains (extracted)--> tests/test_inventory.py#InventoryTests.test_inventory_only_reads_and_classifies_extensions [tests/test_inventory.py:L12-L32]
- tests/test_inventory.py#InventoryTests [tests/test_inventory.py:L11-L77] --contains (extracted)--> tests/test_inventory.py#InventoryTests.test_nonexistent_directory_is_rejected [tests/test_inventory.py:L60-L63]
- tests/test_inventory.py#InventoryTests [tests/test_inventory.py:L11-L77] --contains (extracted)--> tests/test_inventory.py#InventoryTests.test_symlink_not_followed [tests/test_inventory.py:L65-L77]
- tests/test_inventory.py#InventoryTests [tests/test_inventory.py:L11-L77] --contains (extracted)--> tests/test_inventory.py#InventoryTests.test_universal_categories_and_archives_not_opened [tests/test_inventory.py:L34-L58]
- tests/test_inventory.py#InventoryTests.test_inventory_only_reads_and_classifies_extensions [tests/test_inventory.py:L12-L32] --calls (inferred)--> src/archivia/inventory.py#inventory [src/archivia/inventory.py:L42-L115]
- tests/test_inventory.py#InventoryTests.test_inventory_only_reads_and_classifies_extensions [tests/test_inventory.py:L12-L32] --calls (inferred)--> tests/support.py#temporary_test_directory [tests/support.py:L17-L21]
- tests/test_inventory.py#InventoryTests.test_nonexistent_directory_is_rejected [tests/test_inventory.py:L60-L63] --calls (inferred)--> src/archivia/inventory.py#inventory [src/archivia/inventory.py:L42-L115]
- tests/test_inventory.py#InventoryTests.test_nonexistent_directory_is_rejected [tests/test_inventory.py:L60-L63] --calls (inferred)--> tests/support.py#temporary_test_directory [tests/support.py:L17-L21]
- tests/test_inventory.py#InventoryTests.test_symlink_not_followed [tests/test_inventory.py:L65-L77] --calls (inferred)--> src/archivia/inventory.py#inventory [src/archivia/inventory.py:L42-L115]
- tests/test_inventory.py#InventoryTests.test_symlink_not_followed [tests/test_inventory.py:L65-L77] --calls (inferred)--> tests/support.py#temporary_test_directory [tests/support.py:L17-L21]
- tests/test_inventory.py#InventoryTests.test_universal_categories_and_archives_not_opened [tests/test_inventory.py:L34-L58] --calls (inferred)--> src/archivia/inventory.py#inventory [src/archivia/inventory.py:L42-L115]
- tests/test_inventory.py#InventoryTests.test_universal_categories_and_archives_not_opened [tests/test_inventory.py:L34-L58] --calls (inferred)--> tests/support.py#temporary_test_directory [tests/support.py:L17-L21]

## Relações de entrada

- tests/test_inventory.py [tests/test_inventory.py:L1-L82] --contains (extracted)--> tests/test_inventory.py#InventoryTests [tests/test_inventory.py:L11-L77]
- tests/test_inventory.py#InventoryTests [tests/test_inventory.py:L11-L77] --contains (extracted)--> tests/test_inventory.py#InventoryTests.test_inventory_only_reads_and_classifies_extensions [tests/test_inventory.py:L12-L32]
- tests/test_inventory.py#InventoryTests [tests/test_inventory.py:L11-L77] --contains (extracted)--> tests/test_inventory.py#InventoryTests.test_nonexistent_directory_is_rejected [tests/test_inventory.py:L60-L63]
- tests/test_inventory.py#InventoryTests [tests/test_inventory.py:L11-L77] --contains (extracted)--> tests/test_inventory.py#InventoryTests.test_symlink_not_followed [tests/test_inventory.py:L65-L77]
- tests/test_inventory.py#InventoryTests [tests/test_inventory.py:L11-L77] --contains (extracted)--> tests/test_inventory.py#InventoryTests.test_universal_categories_and_archives_not_opened [tests/test_inventory.py:L34-L58]
