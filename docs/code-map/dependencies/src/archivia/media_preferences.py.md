# src/archivia/media_preferences.py

## Símbolos

- src/archivia/media_preferences.py [src/archivia/media_preferences.py:L1-L38]
- src/archivia/media_preferences.py#_settings [src/archivia/media_preferences.py:L14-L18]
- src/archivia/media_preferences.py#autoplay_enabled [src/archivia/media_preferences.py:L21-L30]
- src/archivia/media_preferences.py#set_autoplay_enabled [src/archivia/media_preferences.py:L33-L37]

## Relações de saída

- src/archivia/media_preferences.py [src/archivia/media_preferences.py:L1-L38] --contains (extracted)--> src/archivia/media_preferences.py#_settings [src/archivia/media_preferences.py:L14-L18]
- src/archivia/media_preferences.py [src/archivia/media_preferences.py:L1-L38] --contains (extracted)--> src/archivia/media_preferences.py#autoplay_enabled [src/archivia/media_preferences.py:L21-L30]
- src/archivia/media_preferences.py [src/archivia/media_preferences.py:L1-L38] --contains (extracted)--> src/archivia/media_preferences.py#set_autoplay_enabled [src/archivia/media_preferences.py:L33-L37]
- src/archivia/media_preferences.py [src/archivia/media_preferences.py:L1-L38] --imports (extracted)--> PySide6.QtCore [referência não resolvida]
- src/archivia/media_preferences.py#autoplay_enabled [src/archivia/media_preferences.py:L21-L30] --calls (extracted)--> src/archivia/media_preferences.py#_settings [src/archivia/media_preferences.py:L14-L18]
- src/archivia/media_preferences.py#set_autoplay_enabled [src/archivia/media_preferences.py:L33-L37] --calls (extracted)--> src/archivia/media_preferences.py#_settings [src/archivia/media_preferences.py:L14-L18]

## Relações de entrada

- src/archivia/gui.py#ArchivIAWindow.__init__ [src/archivia/gui.py:L54-L1064] --calls (inferred)--> src/archivia/media_preferences.py#autoplay_enabled [src/archivia/media_preferences.py:L21-L30]
- src/archivia/gui.py#ArchivIAWindow._change_media_autoplay [src/archivia/gui.py:L1066-L1067] --calls (inferred)--> src/archivia/media_preferences.py#set_autoplay_enabled [src/archivia/media_preferences.py:L33-L37]
- src/archivia/gui_video.py#LocalVideoPlayer.open_local [src/archivia/gui_video.py:L281-L297] --calls (inferred)--> src/archivia/media_preferences.py#autoplay_enabled [src/archivia/media_preferences.py:L21-L30]
- src/archivia/media_preferences.py [src/archivia/media_preferences.py:L1-L38] --contains (extracted)--> src/archivia/media_preferences.py#_settings [src/archivia/media_preferences.py:L14-L18]
- src/archivia/media_preferences.py [src/archivia/media_preferences.py:L1-L38] --contains (extracted)--> src/archivia/media_preferences.py#autoplay_enabled [src/archivia/media_preferences.py:L21-L30]
- src/archivia/media_preferences.py [src/archivia/media_preferences.py:L1-L38] --contains (extracted)--> src/archivia/media_preferences.py#set_autoplay_enabled [src/archivia/media_preferences.py:L33-L37]
- src/archivia/media_preferences.py#autoplay_enabled [src/archivia/media_preferences.py:L21-L30] --calls (extracted)--> src/archivia/media_preferences.py#_settings [src/archivia/media_preferences.py:L14-L18]
- src/archivia/media_preferences.py#set_autoplay_enabled [src/archivia/media_preferences.py:L33-L37] --calls (extracted)--> src/archivia/media_preferences.py#_settings [src/archivia/media_preferences.py:L14-L18]
- tests/test_media_autoplay_v2.py#MediaAutoplayPreferenceTests.test_absent_setting_defaults_to_manual [tests/test_media_autoplay_v2.py:L48-L49] --calls (inferred)--> src/archivia/media_preferences.py#autoplay_enabled [src/archivia/media_preferences.py:L21-L30]
- tests/test_media_autoplay_v2.py#MediaAutoplayPreferenceTests.test_enabled_and_disabled_are_persistent [tests/test_media_autoplay_v2.py:L51-L59] --calls (inferred)--> src/archivia/media_preferences.py#autoplay_enabled [src/archivia/media_preferences.py:L21-L30]
- tests/test_media_autoplay_v2.py#MediaAutoplayPreferenceTests.test_enabled_and_disabled_are_persistent [tests/test_media_autoplay_v2.py:L51-L59] --calls (inferred)--> src/archivia/media_preferences.py#set_autoplay_enabled [src/archivia/media_preferences.py:L33-L37]
- tests/test_media_autoplay_v2.py#MediaAutoplayPreferenceTests.test_invalid_values_do_not_enable_autoplay [tests/test_media_autoplay_v2.py:L61-L64] --calls (inferred)--> src/archivia/media_preferences.py#autoplay_enabled [src/archivia/media_preferences.py:L21-L30]
