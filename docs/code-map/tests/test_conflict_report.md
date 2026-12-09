# tests/test_conflict_report.py

- ConflictReportTests · class · L9-L111 — class ConflictReportTests(unittest.TestCase)
- setUp · method · L10-L27 — def setUp(self)
- tearDown · method · L29-L31 — def tearDown(self)
- report · method · L33-L39 — def report(self, args=None, plan=None, snapshot=None)
- test_identical_preserves_both_files · method · L41-L49 — def test_identical_preserves_both_files(self)
- test_different_content_suggests_unused_filename_without_creating · method · L51-L59 — def test_different_content_suggests_unused_filename_without_creating(self)
- test_inconclusive_when_source_changes · method · L61-L65 — def test_inconclusive_when_source_changes(self)
- test_report_limit_and_snapshot_validation · method · L67-L73 — def test_report_limit_and_snapshot_validation(self)
- test_ambiguous_conflict_does_not_guess_a_source · method · L75-L88 — def test_ambiguous_conflict_does_not_guess_a_source(self)
- test_agent_uses_report_on_next_question · method · L90-L111 — def test_agent_uses_report_on_next_question(self)
