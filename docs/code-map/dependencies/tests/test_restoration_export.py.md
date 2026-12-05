# tests/test_restoration_export.py

## Símbolos

- tests/test_restoration_export.py [tests/test_restoration_export.py:L1-L65]
- tests/test_restoration_export.py#ExportTests [tests/test_restoration_export.py:L14-L64]
- tests/test_restoration_export.py#ExportTests.setUp [tests/test_restoration_export.py:L15-L22]
- tests/test_restoration_export.py#ExportTests.test_jpeg_and_bmp [tests/test_restoration_export.py:L32-L38]
- tests/test_restoration_export.py#ExportTests.test_lossless_png_and_tiff [tests/test_restoration_export.py:L24-L30]
- tests/test_restoration_export.py#ExportTests.test_refuse_original_and_existing_file [tests/test_restoration_export.py:L48-L56]
- tests/test_restoration_export.py#ExportTests.test_reject_transparency_and_mismatched_extension [tests/test_restoration_export.py:L58-L64]
- tests/test_restoration_export.py#ExportTests.test_webp_lossless [tests/test_restoration_export.py:L40-L46]

## Relações de saída

- tests/test_restoration_export.py [tests/test_restoration_export.py:L1-L65] --contains (extracted)--> tests/test_restoration_export.py#ExportTests [tests/test_restoration_export.py:L14-L64]
- tests/test_restoration_export.py [tests/test_restoration_export.py:L1-L65] --imports (extracted)--> PIL [referência não resolvida]
- tests/test_restoration_export.py [tests/test_restoration_export.py:L1-L65] --imports (extracted)--> archivia.restoration_export [referência não resolvida]
- tests/test_restoration_export.py [tests/test_restoration_export.py:L1-L65] --imports (extracted)--> pathlib [referência não resolvida]
- tests/test_restoration_export.py [tests/test_restoration_export.py:L1-L65] --imports (extracted)--> tempfile [referência não resolvida]
- tests/test_restoration_export.py [tests/test_restoration_export.py:L1-L65] --imports (extracted)--> unittest [referência não resolvida]
- tests/test_restoration_export.py#ExportTests [tests/test_restoration_export.py:L14-L64] --contains (extracted)--> tests/test_restoration_export.py#ExportTests.setUp [tests/test_restoration_export.py:L15-L22]
- tests/test_restoration_export.py#ExportTests [tests/test_restoration_export.py:L14-L64] --contains (extracted)--> tests/test_restoration_export.py#ExportTests.test_jpeg_and_bmp [tests/test_restoration_export.py:L32-L38]
- tests/test_restoration_export.py#ExportTests [tests/test_restoration_export.py:L14-L64] --contains (extracted)--> tests/test_restoration_export.py#ExportTests.test_lossless_png_and_tiff [tests/test_restoration_export.py:L24-L30]
- tests/test_restoration_export.py#ExportTests [tests/test_restoration_export.py:L14-L64] --contains (extracted)--> tests/test_restoration_export.py#ExportTests.test_refuse_original_and_existing_file [tests/test_restoration_export.py:L48-L56]
- tests/test_restoration_export.py#ExportTests [tests/test_restoration_export.py:L14-L64] --contains (extracted)--> tests/test_restoration_export.py#ExportTests.test_reject_transparency_and_mismatched_extension [tests/test_restoration_export.py:L58-L64]
- tests/test_restoration_export.py#ExportTests [tests/test_restoration_export.py:L14-L64] --contains (extracted)--> tests/test_restoration_export.py#ExportTests.test_webp_lossless [tests/test_restoration_export.py:L40-L46]
- tests/test_restoration_export.py#ExportTests.test_jpeg_and_bmp [tests/test_restoration_export.py:L32-L38] --calls (inferred)--> src/archivia/restoration_export.py#export_restored_image [src/archivia/restoration_export.py:L11-L49]
- tests/test_restoration_export.py#ExportTests.test_lossless_png_and_tiff [tests/test_restoration_export.py:L24-L30] --calls (inferred)--> src/archivia/restoration_export.py#export_restored_image [src/archivia/restoration_export.py:L11-L49]
- tests/test_restoration_export.py#ExportTests.test_refuse_original_and_existing_file [tests/test_restoration_export.py:L48-L56] --calls (inferred)--> src/archivia/restoration_export.py#export_restored_image [src/archivia/restoration_export.py:L11-L49]
- tests/test_restoration_export.py#ExportTests.test_reject_transparency_and_mismatched_extension [tests/test_restoration_export.py:L58-L64] --calls (inferred)--> src/archivia/restoration_export.py#export_restored_image [src/archivia/restoration_export.py:L11-L49]
- tests/test_restoration_export.py#ExportTests.test_webp_lossless [tests/test_restoration_export.py:L40-L46] --calls (inferred)--> src/archivia/restoration_export.py#export_restored_image [src/archivia/restoration_export.py:L11-L49]

## Relações de entrada

- tests/test_restoration_export.py [tests/test_restoration_export.py:L1-L65] --contains (extracted)--> tests/test_restoration_export.py#ExportTests [tests/test_restoration_export.py:L14-L64]
- tests/test_restoration_export.py#ExportTests [tests/test_restoration_export.py:L14-L64] --contains (extracted)--> tests/test_restoration_export.py#ExportTests.setUp [tests/test_restoration_export.py:L15-L22]
- tests/test_restoration_export.py#ExportTests [tests/test_restoration_export.py:L14-L64] --contains (extracted)--> tests/test_restoration_export.py#ExportTests.test_jpeg_and_bmp [tests/test_restoration_export.py:L32-L38]
- tests/test_restoration_export.py#ExportTests [tests/test_restoration_export.py:L14-L64] --contains (extracted)--> tests/test_restoration_export.py#ExportTests.test_lossless_png_and_tiff [tests/test_restoration_export.py:L24-L30]
- tests/test_restoration_export.py#ExportTests [tests/test_restoration_export.py:L14-L64] --contains (extracted)--> tests/test_restoration_export.py#ExportTests.test_refuse_original_and_existing_file [tests/test_restoration_export.py:L48-L56]
- tests/test_restoration_export.py#ExportTests [tests/test_restoration_export.py:L14-L64] --contains (extracted)--> tests/test_restoration_export.py#ExportTests.test_reject_transparency_and_mismatched_extension [tests/test_restoration_export.py:L58-L64]
- tests/test_restoration_export.py#ExportTests [tests/test_restoration_export.py:L14-L64] --contains (extracted)--> tests/test_restoration_export.py#ExportTests.test_webp_lossless [tests/test_restoration_export.py:L40-L46]
