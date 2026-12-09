# tests/test_queue_move.py

- QueueMoveTests · class · L11-L99 — class QueueMoveTests(unittest.TestCase)
- setUp · method · L12-L27 — def setUp(self)
- tearDown · method · L29-L31 — def tearDown(self)
- run_queue · method · L33-L38 — def run_queue(self, files=None, approval=APPROVAL_PHRASE, **kw)
- test_moves_all_approved_without_touching_other_files · method · L40-L49 — def test_moves_all_approved_without_touching_other_files(self)
- test_interrupt_between_files_preserves_remaining_origins · method · L51-L64 — def test_interrupt_between_files_preserves_remaining_origins(self)
- test_safe_collision_is_reported_and_remaining_files_are_moved · method · L66-L77 — def test_safe_collision_is_reported_and_remaining_files_are_moved(self)
- test_reject_bad_authorization_or_unplanned_files · method · L79-L86 — def test_reject_bad_authorization_or_unplanned_files(self)
- test_inconclusive_copy_stops_queue · method · L88-L99 — def test_inconclusive_copy_stops_queue(self)
