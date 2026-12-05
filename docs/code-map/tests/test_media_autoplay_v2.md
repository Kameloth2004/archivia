# tests/test_media_autoplay_v2.py

- MediaAutoplayPreferenceTests · class · L24-L92 — class MediaAutoplayPreferenceTests(unittest.TestCase)
- setUpClass · method · L26-L27 — def setUpClass(cls)
- setUp · method · L29-L39 — def setUp(self)
- tearDown · method · L41-L46 — def tearDown(self)
- test_absent_setting_defaults_to_manual · method · L48-L49 — def test_absent_setting_defaults_to_manual(self)
- test_enabled_and_disabled_are_persistent · method · L51-L59 — def test_enabled_and_disabled_are_persistent(self)
- test_invalid_values_do_not_enable_autoplay · method · L61-L64 — def test_invalid_values_do_not_enable_autoplay(self)
- test_manual_mode_does_not_start_on_open · method · L66-L71 — def test_manual_mode_does_not_start_on_open(self)
- test_enabled_mode_starts_audio_on_open · method · L73-L77 — def test_enabled_mode_starts_audio_on_open(self)
- test_enabled_mode_starts_video_on_open · method · L79-L84 — def test_enabled_mode_starts_video_on_open(self)
- test_release_does_not_autoplay · method · L86-L92 — def test_release_does_not_autoplay(self)
