# tests/test_inventory.py

- InventoryTests · class · L12-L99 — class InventoryTests(unittest.TestCase)
- test_inventory_only_reads_and_classifies_extensions · method · L13-L33 — def test_inventory_only_reads_and_classifies_extensions(self)
- test_universal_categories_and_archives_not_opened · method · L35-L59 — def test_universal_categories_and_archives_not_opened(self): # TEST-ONLY: bytes falsos apenas para verificar reconhecimento por extensão.
- test_nonexistent_directory_is_rejected · method · L61-L64 — def test_nonexistent_directory_is_rejected(self)
- test_symlink_not_followed · method · L66-L78 — def test_symlink_not_followed(self)
- test_junction_is_excluded_by_shared_validators · method · L80-L99 — def test_junction_is_excluded_by_shared_validators(self)
