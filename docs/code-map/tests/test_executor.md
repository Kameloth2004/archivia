# tests/test_executor.py

- ExecutorTests · class · L12-L240 — class ExecutorTests(unittest.TestCase)
- _setup · method · L13-L23 — def _setup(self, tmp)
- test_moves_one_fixture_with_explicit_approval_and_journal · method · L25-L39 — def test_moves_one_fixture_with_explicit_approval_and_journal(self)
- test_inspect_completed_move_without_recovery · method · L41-L50 — def test_inspect_completed_move_without_recovery(self)
- test_inspect_interrupted_move_leaves_files_untouched · method · L52-L70 — def test_inspect_interrupted_move_leaves_files_untouched(self): # TEST-ONLY: falha controlada depois do hardlink e antes de apagar origem.
- test_recover_interrupted_fixture_with_verified_hardlink · method · L72-L92 — def test_recover_interrupted_fixture_with_verified_hardlink(self)
- test_recovery_rejects_wrong_identity_and_missing_confirmation · method · L94-L110 — def test_recovery_rejects_wrong_identity_and_missing_confirmation(self)
- test_recovery_rejects_completed_operation_and_does_not_delete · method · L112-L120 — def test_recovery_rejects_completed_operation_and_does_not_delete(self)
- test_inspection_rejects_corrupt_journal_and_outside_runtime · method · L122-L135 — def test_inspection_rejects_corrupt_journal_and_outside_runtime(self)
- test_move_refuses_concurrent_fixture_lock · method · L137-L150 — def test_move_refuses_concurrent_fixture_lock(self)
- test_recovery_refuses_concurrent_fixture_lock · method · L152-L168 — def test_recovery_refuses_concurrent_fixture_lock(self)
- test_move_rechecks_source_after_destination_logged · method · L170-L191 — def test_move_rechecks_source_after_destination_logged(self)
- mutate_after_record · function · L176-L179 — def mutate_after_record(journal, event, original, target)
- test_rejects_missing_approval_and_preserves_fixture · method · L193-L199 — def test_rejects_missing_approval_and_preserves_fixture(self)
- test_rejects_occupied_target_and_changed_source · method · L201-L214 — def test_rejects_occupied_target_and_changed_source(self)
- test_rejects_tampered_and_partial_plans · method · L216-L231 — def test_rejects_tampered_and_partial_plans(self)
- test_rejects_destination_outside_test_runtime · method · L233-L240 — def test_rejects_destination_outside_test_runtime(self)
