# src/archivia/restoration_export.py

## Símbolos

- src/archivia/restoration_export.py [src/archivia/restoration_export.py:L1-L50]
- src/archivia/restoration_export.py#export_restored_image [src/archivia/restoration_export.py:L11-L49]

## Relações de saída

- src/archivia/restoration_export.py [src/archivia/restoration_export.py:L1-L50] --contains (extracted)--> src/archivia/restoration_export.py#export_restored_image [src/archivia/restoration_export.py:L11-L49]
- src/archivia/restoration_export.py [src/archivia/restoration_export.py:L1-L50] --imports (extracted)--> PIL [referência não resolvida]
- src/archivia/restoration_export.py [src/archivia/restoration_export.py:L1-L50] --imports (extracted)--> os [referência não resolvida]
- src/archivia/restoration_export.py [src/archivia/restoration_export.py:L1-L50] --imports (extracted)--> pathlib [referência não resolvida]
- src/archivia/restoration_export.py [src/archivia/restoration_export.py:L1-L50] --imports (extracted)--> tempfile [referência não resolvida]

## Relações de entrada

- src/archivia/gui_restoration.py#RestorationDialog._save_as.operation [src/archivia/gui_restoration.py:L2257-L2260] --calls (inferred)--> src/archivia/restoration_export.py#export_restored_image [src/archivia/restoration_export.py:L11-L49]
- src/archivia/gui_restoration_upscale.py#_ExportWorker.run [src/archivia/gui_restoration_upscale.py:L22-L26] --calls (inferred)--> src/archivia/restoration_export.py#export_restored_image [src/archivia/restoration_export.py:L11-L49]
- src/archivia/restoration_export.py [src/archivia/restoration_export.py:L1-L50] --contains (extracted)--> src/archivia/restoration_export.py#export_restored_image [src/archivia/restoration_export.py:L11-L49]
- tests/test_restoration_ai_upscale.py#UpscaleTests.test_full_resolution_png_export [tests/test_restoration_ai_upscale.py:L103-L118] --calls (inferred)--> src/archivia/restoration_export.py#export_restored_image [src/archivia/restoration_export.py:L11-L49]
- tests/test_restoration_export.py#ExportTests.test_jpeg_and_bmp [tests/test_restoration_export.py:L32-L38] --calls (inferred)--> src/archivia/restoration_export.py#export_restored_image [src/archivia/restoration_export.py:L11-L49]
- tests/test_restoration_export.py#ExportTests.test_lossless_png_and_tiff [tests/test_restoration_export.py:L24-L30] --calls (inferred)--> src/archivia/restoration_export.py#export_restored_image [src/archivia/restoration_export.py:L11-L49]
- tests/test_restoration_export.py#ExportTests.test_refuse_original_and_existing_file [tests/test_restoration_export.py:L48-L56] --calls (inferred)--> src/archivia/restoration_export.py#export_restored_image [src/archivia/restoration_export.py:L11-L49]
- tests/test_restoration_export.py#ExportTests.test_reject_transparency_and_mismatched_extension [tests/test_restoration_export.py:L58-L64] --calls (inferred)--> src/archivia/restoration_export.py#export_restored_image [src/archivia/restoration_export.py:L11-L49]
- tests/test_restoration_export.py#ExportTests.test_webp_lossless [tests/test_restoration_export.py:L40-L46] --calls (inferred)--> src/archivia/restoration_export.py#export_restored_image [src/archivia/restoration_export.py:L11-L49]
