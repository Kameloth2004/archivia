# src/archivia/audio_artwork.py

## Símbolos

- src/archivia/audio_artwork.py [src/archivia/audio_artwork.py:L1-L101]
- src/archivia/audio_artwork.py#_embedded_pictures [src/archivia/audio_artwork.py:L20-L58]
- src/archivia/audio_artwork.py#decode_embedded_artwork [src/archivia/audio_artwork.py:L61-L81]
- src/archivia/audio_artwork.py#read_audio_artwork [src/archivia/audio_artwork.py:L84-L100]

## Relações de saída

- src/archivia/audio_artwork.py [src/archivia/audio_artwork.py:L1-L101] --contains (extracted)--> src/archivia/audio_artwork.py#_embedded_pictures [src/archivia/audio_artwork.py:L20-L58]
- src/archivia/audio_artwork.py [src/archivia/audio_artwork.py:L1-L101] --contains (extracted)--> src/archivia/audio_artwork.py#decode_embedded_artwork [src/archivia/audio_artwork.py:L61-L81]
- src/archivia/audio_artwork.py [src/archivia/audio_artwork.py:L1-L101] --contains (extracted)--> src/archivia/audio_artwork.py#read_audio_artwork [src/archivia/audio_artwork.py:L84-L100]
- src/archivia/audio_artwork.py [src/archivia/audio_artwork.py:L1-L101] --imports (extracted)--> PySide6.QtCore [referência não resolvida]
- src/archivia/audio_artwork.py [src/archivia/audio_artwork.py:L1-L101] --imports (extracted)--> PySide6.QtGui [referência não resolvida]
- src/archivia/audio_artwork.py [src/archivia/audio_artwork.py:L1-L101] --imports (extracted)--> base64 [referência não resolvida]
- src/archivia/audio_artwork.py [src/archivia/audio_artwork.py:L1-L101] --imports (extracted)--> mutagen [referência não resolvida]
- src/archivia/audio_artwork.py [src/archivia/audio_artwork.py:L1-L101] --imports (extracted)--> mutagen.flac [referência não resolvida]
- src/archivia/audio_artwork.py [src/archivia/audio_artwork.py:L1-L101] --imports (extracted)--> pathlib [referência não resolvida]
- src/archivia/audio_artwork.py [src/archivia/audio_artwork.py:L1-L101] --imports (extracted)--> typing [referência não resolvida]
- src/archivia/audio_artwork.py#read_audio_artwork [src/archivia/audio_artwork.py:L84-L100] --calls (extracted)--> src/archivia/audio_artwork.py#_embedded_pictures [src/archivia/audio_artwork.py:L20-L58]
- src/archivia/audio_artwork.py#read_audio_artwork [src/archivia/audio_artwork.py:L84-L100] --calls (extracted)--> src/archivia/audio_artwork.py#decode_embedded_artwork [src/archivia/audio_artwork.py:L61-L81]

## Relações de entrada

- src/archivia/audio_artwork.py [src/archivia/audio_artwork.py:L1-L101] --contains (extracted)--> src/archivia/audio_artwork.py#_embedded_pictures [src/archivia/audio_artwork.py:L20-L58]
- src/archivia/audio_artwork.py [src/archivia/audio_artwork.py:L1-L101] --contains (extracted)--> src/archivia/audio_artwork.py#decode_embedded_artwork [src/archivia/audio_artwork.py:L61-L81]
- src/archivia/audio_artwork.py [src/archivia/audio_artwork.py:L1-L101] --contains (extracted)--> src/archivia/audio_artwork.py#read_audio_artwork [src/archivia/audio_artwork.py:L84-L100]
- src/archivia/audio_artwork.py#read_audio_artwork [src/archivia/audio_artwork.py:L84-L100] --calls (extracted)--> src/archivia/audio_artwork.py#_embedded_pictures [src/archivia/audio_artwork.py:L20-L58]
- src/archivia/audio_artwork.py#read_audio_artwork [src/archivia/audio_artwork.py:L84-L100] --calls (extracted)--> src/archivia/audio_artwork.py#decode_embedded_artwork [src/archivia/audio_artwork.py:L61-L81]
- src/archivia/audio_thumbnails.py#generate_audio_thumbnail [src/archivia/audio_thumbnails.py:L44-L47] --calls (inferred)--> src/archivia/audio_artwork.py#read_audio_artwork [src/archivia/audio_artwork.py:L84-L100]
- tests/test_audio_thumbnails_v2.py#AudioThumbnailV2Tests.test_cover_png_decodes_and_is_reduced [tests/test_audio_thumbnails_v2.py:L57-L60] --calls (inferred)--> src/archivia/audio_artwork.py#decode_embedded_artwork [src/archivia/audio_artwork.py:L61-L81]
- tests/test_audio_thumbnails_v2.py#AudioThumbnailV2Tests.test_flac_and_mp4_cover_types [tests/test_audio_thumbnails_v2.py:L76-L83] --calls (inferred)--> src/archivia/audio_artwork.py#_embedded_pictures [src/archivia/audio_artwork.py:L20-L58]
- tests/test_audio_thumbnails_v2.py#AudioThumbnailV2Tests.test_front_cover_takes_precedence_in_id3 [tests/test_audio_thumbnails_v2.py:L69-L74] --calls (inferred)--> src/archivia/audio_artwork.py#_embedded_pictures [src/archivia/audio_artwork.py:L20-L58]
- tests/test_audio_thumbnails_v2.py#AudioThumbnailV2Tests.test_large_or_invalid_cover_falls_back_safely [tests/test_audio_thumbnails_v2.py:L62-L67] --calls (inferred)--> src/archivia/audio_artwork.py#decode_embedded_artwork [src/archivia/audio_artwork.py:L61-L81]
- tests/test_audio_thumbnails_v2.py#AudioThumbnailV2Tests.test_mutagen_optional_fallback_does_not_crash [tests/test_audio_thumbnails_v2.py:L156-L161] --calls (inferred)--> src/archivia/audio_artwork.py#read_audio_artwork [src/archivia/audio_artwork.py:L84-L100]
- tests/test_audio_thumbnails_v2.py#AudioThumbnailV2Tests.test_read_mp3_embedded_front_cover_when_mutagen_available [tests/test_audio_thumbnails_v2.py:L85-L96] --calls (inferred)--> src/archivia/audio_artwork.py#read_audio_artwork [src/archivia/audio_artwork.py:L84-L100]
