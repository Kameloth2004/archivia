# tests/test_video_thumbnails_v2.py

- VideoThumbnailTests · class · L22-L140 — class VideoThumbnailTests(unittest.TestCase)
- setUpClass · method · L24-L25 — def setUpClass(cls)
- setUp · method · L27-L34 — def setUp(self)
- tearDown · method · L36-L38 — def tearDown(self)
- test_rejects_old_generation_and_nonvideo · method · L40-L44 — def test_rejects_old_generation_and_nonvideo(self)
- test_capture_emits_image_then_releases_source · method · L46-L66 — def test_capture_emits_image_then_releases_source(self)
- Frame · class · L54-L58 — class Frame
- isValid · method · L55-L56 — def isValid(self)
- toImage · method · L57-L58 — def toImage(self)
- test_reset_discards_pending_and_active_work · method · L68-L77 — def test_reset_discards_pending_and_active_work(self)
- test_cache_hit_returns_without_decoding · method · L79-L89 — def test_cache_hit_returns_without_decoding(self)
- test_failed_file_is_not_decoded_again_for_same_identity · method · L91-L101 — def test_failed_file_is_not_decoded_again_for_same_identity(self)
- test_first_frame_does_not_require_seek · method · L103-L113 — def test_first_frame_does_not_require_seek(self)
- test_timeout_does_not_abort_next_generation · method · L115-L119 — def test_timeout_does_not_abort_next_generation(self)
- test_explorer_can_apply_video_overlay_to_matching_item · method · L121-L140 — def test_explorer_can_apply_video_overlay_to_matching_item(self)
