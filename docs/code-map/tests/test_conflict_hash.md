# tests/test_conflict_hash.py

- PlanConflictHashTests · class · L10-L108 — class PlanConflictHashTests(unittest.TestCase)
- setUp · method · L11-L29 — def setUp(self)
- tearDown · method · L31-L33 — def tearDown(self)
- verify · method · L35-L40 — def verify(self, name="a.jpg")
- test_identical_bytes_confirm_duplicate_read_only · method · L42-L48 — def test_identical_bytes_confirm_duplicate_read_only(self)
- test_different_bytes_confirm_conflict_not_duplicate · method · L50-L55 — def test_different_bytes_confirm_conflict_not_duplicate(self)
- test_modified_source_is_inconclusive · method · L57-L61 — def test_modified_source_is_inconclusive(self)
- test_missing_destination_is_inconclusive · method · L63-L66 — def test_missing_destination_is_inconclusive(self)
- test_reject_ambiguous_or_unplanned_names · method · L68-L78 — def test_reject_ambiguous_or_unplanned_names(self)
- test_reject_stale_snapshot · method · L80-L87 — def test_reject_stale_snapshot(self)
- test_agent_calls_hash_tool_across_turns · method · L89-L108 — def test_agent_calls_hash_tool_across_turns(self)
