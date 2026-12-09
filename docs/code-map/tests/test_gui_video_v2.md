# tests/test_gui_video_v2.py

- VideoPlayerV2Tests · class · L27-L109 — class VideoPlayerV2Tests(unittest.TestCase)
- setUpClass · method · L29-L30 — def setUpClass(cls)
- setUp · method · L32-L43 — def setUp(self): # Os testes não dependem da preferência persistente do usuário.
- tearDown · method · L45-L48 — def tearDown(self)
- _expected · method · L50-L52 — def _expected(self, path)
- test_extensions_and_time_format · method · L54-L59 — def test_extensions_and_time_format(self)
- test_open_does_not_autoplay_and_release_clears_source · method · L61-L67 — def test_open_does_not_autoplay_and_release_clears_source(self)
- test_seek_clamps_to_duration_and_requires_seekable · method · L69-L79 — def test_seek_clamps_to_duration_and_requires_seekable(self)
- test_video_dialog_does_not_submit_image_or_autoplay · method · L81-L91 — def test_video_dialog_does_not_submit_image_or_autoplay(self)
- test_navigation_out_of_video_releases_player · method · L93-L109 — def test_navigation_out_of_video_releases_player(self)
