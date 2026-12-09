# tests/test_audio_thumbnails_v2.py

- AudioThumbnailV2Tests · class · L30-L161 — class AudioThumbnailV2Tests(unittest.TestCase)
- setUpClass · method · L32-L33 — def setUpClass(cls)
- setUp · method · L35-L39 — def setUp(self)
- tearDown · method · L41-L42 — def tearDown(self)
- png_bytes · method · L45-L55 — def png_bytes() -> bytes
- test_cover_png_decodes_and_is_reduced · method · L57-L60 — def test_cover_png_decodes_and_is_reduced(self)
- test_large_or_invalid_cover_falls_back_safely · method · L62-L67 — def test_large_or_invalid_cover_falls_back_safely(self)
- test_front_cover_takes_precedence_in_id3 · method · L69-L74 — def test_front_cover_takes_precedence_in_id3(self)
- test_flac_and_mp4_cover_types · method · L76-L83 — def test_flac_and_mp4_cover_types(self)
- test_read_mp3_embedded_front_cover_when_mutagen_available · method · L85-L96 — def test_read_mp3_embedded_front_cover_when_mutagen_available(self)
- test_missing_artwork_uses_music_symbol · method · L98-L103 — def test_missing_artwork_uses_music_symbol(self)
- test_unchanged_audio_task_emits_image · method · L105-L120 — def test_unchanged_audio_task_emits_image(self)
- test_modified_audio_is_not_published · method · L122-L134 — def test_modified_audio_is_not_published(self)
- test_old_generation_does_not_replace_audio_icon · method · L136-L154 — def test_old_generation_does_not_replace_audio_icon(self)
- test_mutagen_optional_fallback_does_not_crash · method · L156-L161 — def test_mutagen_optional_fallback_does_not_crash(self): # A leitura de arquivo inválido (ou sem capa) nunca altera a origem.
