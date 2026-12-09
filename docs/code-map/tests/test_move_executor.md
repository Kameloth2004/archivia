# tests/test_move_executor.py

- ApprovedMoveTests · class · L10-L97 — class ApprovedMoveTests(unittest.TestCase)
- setUp · method · L11-L23 — def setUp(self)
- tearDown · method · L25-L27 — def tearDown(self)
- new_plan · method · L29-L35 — def new_plan(self)
- move · method · L37-L43 — def move(self, approval=APPROVAL_PHRASE, name="foto.jpg", plan=None)
- test_real_move_requires_approval_and_checks_hash · method · L45-L55 — def test_real_move_requires_approval_and_checks_hash(self)
- test_destination_collision_never_overwrites · method · L57-L62 — def test_destination_collision_never_overwrites(self)
- test_modified_source_keeps_original_and_no_target · method · L64-L69 — def test_modified_source_keeps_original_and_no_target(self)
- test_reject_blocked_and_ambiguous_files · method · L71-L80 — def test_reject_blocked_and_ambiguous_files(self)
- test_wrong_snapshot_or_unknown_file_rejected · method · L82-L88 — def test_wrong_snapshot_or_unknown_file_rejected(self)
- test_simulation_tool_registry_does_not_expose_executor · method · L90-L97 — def test_simulation_tool_registry_does_not_expose_executor(self)
