# tests/test_recursive_plan.py

- RecursivePlanningTests · class · L12-L143 — class RecursivePlanningTests(unittest.TestCase)
- setup_case · method · L13-L25 — def setup_case(self, tmp)
- test_recursion_and_name_conflicts_do_not_move_anything · method · L27-L48 — def test_recursion_and_name_conflicts_do_not_move_anything(self)
- test_partial_plan_is_explicit · method · L50-L58 — def test_partial_plan_is_explicit(self)
- test_existing_destination_blocks_without_replacement · method · L60-L66 — def test_existing_destination_blocks_without_replacement(self)
- test_nested_destination_skips_files_already_inside · method · L68-L81 — def test_nested_destination_skips_files_already_inside(self)
- test_same_folder_is_still_rejected · method · L83-L87 — def test_same_folder_is_still_rejected(self)
- test_model_tool_is_allowlisted_and_bounded · method · L89-L117 — def test_model_tool_is_allowlisted_and_bounded(self)
- test_ollama_mock_requests_plan_but_never_executes · method · L119-L143 — def test_ollama_mock_requests_plan_but_never_executes(self)
