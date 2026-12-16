# src/archivia/audio_thumbnails.py

## Símbolos

- src/archivia/audio_thumbnails.py [src/archivia/audio_thumbnails.py:L1-L48]
- src/archivia/audio_thumbnails.py#audio_placeholder [src/archivia/audio_thumbnails.py:L16-L41]
- src/archivia/audio_thumbnails.py#generate_audio_thumbnail [src/archivia/audio_thumbnails.py:L44-L47]

## Relações de saída

- src/archivia/audio_thumbnails.py [src/archivia/audio_thumbnails.py:L1-L48] --contains (extracted)--> src/archivia/audio_thumbnails.py#audio_placeholder [src/archivia/audio_thumbnails.py:L16-L41]
- src/archivia/audio_thumbnails.py [src/archivia/audio_thumbnails.py:L1-L48] --contains (extracted)--> src/archivia/audio_thumbnails.py#generate_audio_thumbnail [src/archivia/audio_thumbnails.py:L44-L47]
- src/archivia/audio_thumbnails.py [src/archivia/audio_thumbnails.py:L1-L48] --imports (extracted)--> .audio_artwork [referência não resolvida]
- src/archivia/audio_thumbnails.py [src/archivia/audio_thumbnails.py:L1-L48] --imports (extracted)--> PySide6.QtCore [referência não resolvida]
- src/archivia/audio_thumbnails.py [src/archivia/audio_thumbnails.py:L1-L48] --imports (extracted)--> PySide6.QtGui [referência não resolvida]
- src/archivia/audio_thumbnails.py#generate_audio_thumbnail [src/archivia/audio_thumbnails.py:L44-L47] --calls (extracted)--> src/archivia/audio_thumbnails.py#audio_placeholder [src/archivia/audio_thumbnails.py:L16-L41]
- src/archivia/audio_thumbnails.py#generate_audio_thumbnail [src/archivia/audio_thumbnails.py:L44-L47] --calls (inferred)--> src/archivia/audio_artwork.py#read_audio_artwork [src/archivia/audio_artwork.py:L84-L100]

## Relações de entrada

- src/archivia/audio_thumbnails.py [src/archivia/audio_thumbnails.py:L1-L48] --contains (extracted)--> src/archivia/audio_thumbnails.py#audio_placeholder [src/archivia/audio_thumbnails.py:L16-L41]
- src/archivia/audio_thumbnails.py [src/archivia/audio_thumbnails.py:L1-L48] --contains (extracted)--> src/archivia/audio_thumbnails.py#generate_audio_thumbnail [src/archivia/audio_thumbnails.py:L44-L47]
- src/archivia/audio_thumbnails.py#generate_audio_thumbnail [src/archivia/audio_thumbnails.py:L44-L47] --calls (extracted)--> src/archivia/audio_thumbnails.py#audio_placeholder [src/archivia/audio_thumbnails.py:L16-L41]
- src/archivia/gui_explorer.py#_AudioThumbnailTask.run [src/archivia/gui_explorer.py:L91-L117] --calls (inferred)--> src/archivia/audio_thumbnails.py#generate_audio_thumbnail [src/archivia/audio_thumbnails.py:L44-L47]
- src/archivia/quick_thumbnails.py#QuickThumbnails.requestImage [src/archivia/quick_thumbnails.py:L74-L97] --calls (inferred)--> src/archivia/audio_thumbnails.py#generate_audio_thumbnail [src/archivia/audio_thumbnails.py:L44-L47]
- tests/test_audio_thumbnails_v2.py#AudioThumbnailV2Tests.test_large_or_invalid_cover_falls_back_safely [tests/test_audio_thumbnails_v2.py:L62-L67] --calls (inferred)--> src/archivia/audio_thumbnails.py#audio_placeholder [src/archivia/audio_thumbnails.py:L16-L41]
- tests/test_audio_thumbnails_v2.py#AudioThumbnailV2Tests.test_missing_artwork_uses_music_symbol [tests/test_audio_thumbnails_v2.py:L98-L103] --calls (inferred)--> src/archivia/audio_thumbnails.py#generate_audio_thumbnail [src/archivia/audio_thumbnails.py:L44-L47]
- tests/test_audio_thumbnails_v2.py#AudioThumbnailV2Tests.test_old_generation_does_not_replace_audio_icon [tests/test_audio_thumbnails_v2.py:L136-L154] --calls (inferred)--> src/archivia/audio_thumbnails.py#audio_placeholder [src/archivia/audio_thumbnails.py:L16-L41]
- tests/test_audio_thumbnails_v2.py#AudioThumbnailV2Tests.test_unchanged_audio_task_emits_image [tests/test_audio_thumbnails_v2.py:L105-L120] --calls (inferred)--> src/archivia/audio_thumbnails.py#audio_placeholder [src/archivia/audio_thumbnails.py:L16-L41]
