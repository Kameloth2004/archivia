# tests/test_image_decode_v2.py

- ImageDecodeTests · class · L21-L129 — class ImageDecodeTests(unittest.TestCase)
- setUpClass · method · L23-L24 — def setUpClass(cls)
- test_png_qt_original_dimensions_and_small_preview · method · L26-L37 — def test_png_qt_original_dimensions_and_small_preview(self)
- test_png_too_many_pixels_fails_before_decode · method · L39-L45 — def test_png_too_many_pixels_fails_before_decode(self)
- test_unknown_file_explains_missing_pillow_or_invalid_file · method · L47-L52 — def test_unknown_file_explains_missing_pillow_or_invalid_file(self)
- test_valid_avif_decodes_with_pillow_when_available · method · L54-L69 — def test_valid_avif_decodes_with_pillow_when_available(self)
- test_jfif_is_indexed_as_image_and_decoded · method · L71-L88 — def test_jfif_is_indexed_as_image_and_decoded(self)
- test_avif_thumbnail_task_uses_shared_fallback · method · L90-L112 — def test_avif_thumbnail_task_uses_shared_fallback(self)
- test_pillow_fallback_when_qt_reader_rejects_valid_png · method · L114-L129 — def test_pillow_fallback_when_qt_reader_rejects_valid_png(self)
