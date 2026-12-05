# tests/test_batch_move.py

- SupervisedBatchTests · class · L11-L107 — class SupervisedBatchTests(unittest.TestCase)
- setUp · method · L12-L23 — def setUp(self)
- tearDown · method · L25-L27 — def tearDown(self)
- plan_now · method · L29-L35 — def plan_now(self)
- run_batch · method · L37-L42 — def run_batch(self, files, approval=APPROVAL_PHRASE, plan=None, progress=None)
- test_batch_moves_all_three_and_reports_progress · method · L44-L56 — def test_batch_moves_all_three_and_reports_progress(self)
- test_batch_skips_collision_and_moves_remaining_files · method · L58-L70 — def test_batch_skips_collision_and_moves_remaining_files(self)
- test_missing_approval_rejects_before_writing · method · L72-L75 — def test_missing_approval_rejects_before_writing(self)
- test_reject_unplanned_or_duplicate_names · method · L77-L83 — def test_reject_unplanned_or_duplicate_names(self)
- test_reject_incomplete_or_different_snapshot · method · L85-L94 — def test_reject_incomplete_or_different_snapshot(self)
- test_copy_preserved_stops_batch_without_removing_other_files · method · L96-L107 — def test_copy_preserved_stops_batch_without_removing_other_files(self)
