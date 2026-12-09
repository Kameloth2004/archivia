# tests/test_gui_restoration_harmony.py

- HarmonyGuiTests · class · L21-L178 — class HarmonyGuiTests(unittest.TestCase)
- setUpClass · method · L23-L24 — def setUpClass(cls)
- setUp · method · L26-L49 — def setUp(self): # The real dialog and widgets are used. Only file loading and the # asynchronous worker dispatch are replaced by deterministic fixtures.
- dispose_dialog · method · L51-L56 — def dispose_dialog(self)
- load_preview · method · L58-L71 — def load_preview(self, model="lama")
- refresh · method · L73-L80 — def refresh(self, enabled=True, strength=80)
- expected · method · L82-L86 — def expected(self, strength=80, intensity=100)
- test_initial_controls_and_model_visibility · method · L88-L101 — def test_initial_controls_and_model_visibility(self)
- test_refresh_from_raw_and_disable_restores_preview · method · L103-L118 — def test_refresh_from_raw_and_disable_restores_preview(self)
- test_intensity_reuses_harmony_and_preserves_protection · method · L120-L133 — def test_intensity_reuses_harmony_and_preserves_protection(self)
- test_apply_records_parameters_and_clears_cache · method · L135-L148 — def test_apply_records_parameters_and_clears_cache(self)
- test_discard_and_delayed_callback · method · L150-L162 — def test_discard_and_delayed_callback(self)
- test_busy_worker_does_not_start_another_refresh · method · L164-L178 — def test_busy_worker_does_not_start_another_refresh(self)
