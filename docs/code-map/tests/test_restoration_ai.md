# tests/test_restoration_ai.py

- SyntheticProvider · class · L13-L20 — class SyntheticProvider
- check · method · L14-L15 — def check(self, folder)
- run · method · L17-L20 — def run(self, request, folder, cancel, progress)
- BlockingProvider · class · L23-L32 — class BlockingProvider(SyntheticProvider)
- __init__ · method · L24-L26 — def __init__(self)
- run · method · L28-L32 — def run(self, request, folder, cancel, progress)
- AiTests · class · L35-L109 — class AiTests(unittest.TestCase)
- setUp · method · L36-L41 — def setUp(self)
- test_request_validation · method · L43-L53 — def test_request_validation(self)
- test_registry_without_provider · method · L55-L59 — def test_registry_without_provider(self)
- test_task_mismatch · method · L61-L64 — def test_task_mismatch(self)
- test_runner_output_and_progress · method · L66-L72 — def test_runner_output_and_progress(self)
- test_runner_busy_and_cancel · method · L74-L86 — def test_runner_busy_and_cancel(self)
- test_preference_availability · method · L88-L95 — def test_preference_availability(self)
- test_preference_roundtrip · method · L97-L109 — def test_preference_roundtrip(self)
