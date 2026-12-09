# tests/test_manual_copy.py

- ManualCopyTests · class · L13-L102 — class ManualCopyTests(unittest.TestCase)
- fixture · method · L14-L21 — def fixture(self, root)
- approve · method · L23-L28 — def approve(self, file, folder)
- test_copies_one_image_with_hash_and_preserves_original · method · L30-L42 — def test_copies_one_image_with_hash_and_preserves_original(self)
- test_requires_exact_approved_paths · method · L44-L53 — def test_requires_exact_approved_paths(self)
- test_refuses_existing_target_without_replacing · method · L55-L63 — def test_refuses_existing_target_without_replacing(self)
- test_rejects_unsupported_extension · method · L65-L70 — def test_rejects_unsupported_extension(self)
- test_rejects_same_source_destination_directory · method · L72-L76 — def test_rejects_same_source_destination_directory(self)
- test_copy_failure_does_not_delete_source · method · L78-L94 — def test_copy_failure_does_not_delete_source(self)
- fail_temp_digest · function · L85-L88 — def fail_temp_digest(path)
- test_collision_case_insensitive_is_rejected · method · L96-L102 — def test_collision_case_insensitive_is_rejected(self)
