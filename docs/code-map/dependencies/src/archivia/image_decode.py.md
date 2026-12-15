# src/archivia/image_decode.py

## Símbolos

- src/archivia/image_decode.py [src/archivia/image_decode.py:L1-L91]
- src/archivia/image_decode.py#_decode_with_pillow [src/archivia/image_decode.py:L48-L90]
- src/archivia/image_decode.py#decode_preview [src/archivia/image_decode.py:L15-L45]

## Relações de saída

- src/archivia/image_decode.py [src/archivia/image_decode.py:L1-L91] --contains (extracted)--> src/archivia/image_decode.py#_decode_with_pillow [src/archivia/image_decode.py:L48-L90]
- src/archivia/image_decode.py [src/archivia/image_decode.py:L1-L91] --contains (extracted)--> src/archivia/image_decode.py#decode_preview [src/archivia/image_decode.py:L15-L45]
- src/archivia/image_decode.py [src/archivia/image_decode.py:L1-L91] --imports (extracted)--> PIL [referência não resolvida]
- src/archivia/image_decode.py [src/archivia/image_decode.py:L1-L91] --imports (extracted)--> PySide6.QtCore [referência não resolvida]
- src/archivia/image_decode.py [src/archivia/image_decode.py:L1-L91] --imports (extracted)--> PySide6.QtGui [referência não resolvida]
- src/archivia/image_decode.py [src/archivia/image_decode.py:L1-L91] --imports (extracted)--> pathlib [referência não resolvida]
- src/archivia/image_decode.py#decode_preview [src/archivia/image_decode.py:L15-L45] --calls (extracted)--> src/archivia/image_decode.py#_decode_with_pillow [src/archivia/image_decode.py:L48-L90]

## Relações de entrada

- src/archivia/gui_explorer.py#_ThumbnailTask.run [src/archivia/gui_explorer.py:L62-L76] --calls (inferred)--> src/archivia/image_decode.py#decode_preview [src/archivia/image_decode.py:L15-L45]
- src/archivia/gui_viewer.py#_ImageLoad.run [src/archivia/gui_viewer.py:L83-L96] --calls (inferred)--> src/archivia/image_decode.py#decode_preview [src/archivia/image_decode.py:L15-L45]
- src/archivia/image_decode.py [src/archivia/image_decode.py:L1-L91] --contains (extracted)--> src/archivia/image_decode.py#_decode_with_pillow [src/archivia/image_decode.py:L48-L90]
- src/archivia/image_decode.py [src/archivia/image_decode.py:L1-L91] --contains (extracted)--> src/archivia/image_decode.py#decode_preview [src/archivia/image_decode.py:L15-L45]
- src/archivia/image_decode.py#decode_preview [src/archivia/image_decode.py:L15-L45] --calls (extracted)--> src/archivia/image_decode.py#_decode_with_pillow [src/archivia/image_decode.py:L48-L90]
- src/archivia/quick_thumbnails.py#QuickThumbnails.requestImage [src/archivia/quick_thumbnails.py:L67-L90] --calls (inferred)--> src/archivia/image_decode.py#decode_preview [src/archivia/image_decode.py:L15-L45]
- tests/test_image_decode_v2.py#ImageDecodeTests.test_jfif_is_indexed_as_image_and_decoded [tests/test_image_decode_v2.py:L71-L88] --calls (inferred)--> src/archivia/image_decode.py#decode_preview [src/archivia/image_decode.py:L15-L45]
- tests/test_image_decode_v2.py#ImageDecodeTests.test_pillow_fallback_when_qt_reader_rejects_valid_png [tests/test_image_decode_v2.py:L114-L129] --calls (inferred)--> src/archivia/image_decode.py#decode_preview [src/archivia/image_decode.py:L15-L45]
- tests/test_image_decode_v2.py#ImageDecodeTests.test_png_qt_original_dimensions_and_small_preview [tests/test_image_decode_v2.py:L26-L37] --calls (inferred)--> src/archivia/image_decode.py#decode_preview [src/archivia/image_decode.py:L15-L45]
- tests/test_image_decode_v2.py#ImageDecodeTests.test_png_too_many_pixels_fails_before_decode [tests/test_image_decode_v2.py:L39-L45] --calls (inferred)--> src/archivia/image_decode.py#decode_preview [src/archivia/image_decode.py:L15-L45]
- tests/test_image_decode_v2.py#ImageDecodeTests.test_unknown_file_explains_missing_pillow_or_invalid_file [tests/test_image_decode_v2.py:L47-L52] --calls (inferred)--> src/archivia/image_decode.py#decode_preview [src/archivia/image_decode.py:L15-L45]
- tests/test_image_decode_v2.py#ImageDecodeTests.test_valid_avif_decodes_with_pillow_when_available [tests/test_image_decode_v2.py:L54-L69] --calls (inferred)--> src/archivia/image_decode.py#decode_preview [src/archivia/image_decode.py:L15-L45]
