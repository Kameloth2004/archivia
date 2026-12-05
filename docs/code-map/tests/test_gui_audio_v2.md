# tests/test_gui_audio_v2.py

- AudioPlayerV2Tests · class · L25-L123 — class AudioPlayerV2Tests(unittest.TestCase)
- setUpClass · method · L27-L28 — def setUpClass(cls)
- setUp · method · L30-L41 — def setUp(self): # Os testes não dependem da preferência persistente do usuário.
- tearDown · method · L43-L46 — def tearDown(self)
- expected · method · L49-L51 — def expected(path)
- test_audio_formats_share_inventory_contract · method · L53-L58 — def test_audio_formats_share_inventory_contract(self)
- test_open_audio_does_not_autoplay_and_uses_audio_surface · method · L60-L69 — def test_open_audio_does_not_autoplay_and_uses_audio_surface(self)
- test_switch_audio_to_video_does_not_keep_cover · method · L71-L82 — def test_switch_audio_to_video_does_not_keep_cover(self)
- test_release_resets_audio_and_source · method · L84-L89 — def test_release_resets_audio_and_source(self)
- test_controls_are_compact_and_accessible · method · L91-L96 — def test_controls_are_compact_and_accessible(self)
- test_viewer_uses_same_player_for_audio · method · L98-L107 — def test_viewer_uses_same_player_for_audio(self)
- test_viewer_switching_audio_to_video_releases_previous_source · method · L109-L123 — def test_viewer_switching_audio_to_video_releases_previous_source(self)
