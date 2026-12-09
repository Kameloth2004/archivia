# tests/test_move_pipeline.py

- MovePipelineTests · class · L15-L127 — class MovePipelineTests(unittest.TestCase)
- _setup · method · L16-L27 — def _setup(self, tmp)
- test_verified_move_after_hash_preserves_content · method · L29-L45 — def test_verified_move_after_hash_preserves_content(self)
- test_requires_distinct_explicit_approval · method · L47-L55 — def test_requires_distinct_explicit_approval(self)
- test_never_overwrites_occupied_destination · method · L57-L64 — def test_never_overwrites_occupied_destination(self)
- test_rejects_partial_and_tampered_plan · method · L66-L77 — def test_rejects_partial_and_tampered_plan(self)
- test_failed_copy_preserves_original · method · L79-L95 — def test_failed_copy_preserves_original(self)
- interrupted_hash · function · L85-L88 — def interrupted_hash(path)
- test_failed_unlink_leaves_source_and_verified_destination · method · L97-L105 — def test_failed_unlink_leaves_source_and_verified_destination(self)
- test_rejects_existing_operation_journal · method · L107-L114 — def test_rejects_existing_operation_journal(self)
- test_rejects_concurrent_lock · method · L116-L127 — def test_rejects_concurrent_lock(self)
