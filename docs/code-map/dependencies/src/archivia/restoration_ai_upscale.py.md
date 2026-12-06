# src/archivia/restoration_ai_upscale.py

## Símbolos

- src/archivia/restoration_ai_upscale.py [src/archivia/restoration_ai_upscale.py:L1-L29]
- src/archivia/restoration_ai_upscale.py#prepare_upscale [src/archivia/restoration_ai_upscale.py:L5-L28]

## Relações de saída

- src/archivia/restoration_ai_upscale.py [src/archivia/restoration_ai_upscale.py:L1-L29] --contains (extracted)--> src/archivia/restoration_ai_upscale.py#prepare_upscale [src/archivia/restoration_ai_upscale.py:L5-L28]
- src/archivia/restoration_ai_upscale.py [src/archivia/restoration_ai_upscale.py:L1-L29] --imports (extracted)--> .restoration_ai [referência não resolvida]

## Relações de entrada

- src/archivia/gui_restoration.py#RestorationDialog._run_kandinsky.operation [src/archivia/gui_restoration.py:L1044-L1068] --calls (inferred)--> src/archivia/restoration_ai_upscale.py#prepare_upscale [src/archivia/restoration_ai_upscale.py:L5-L28]
- src/archivia/restoration_ai_upscale.py [src/archivia/restoration_ai_upscale.py:L1-L29] --contains (extracted)--> src/archivia/restoration_ai_upscale.py#prepare_upscale [src/archivia/restoration_ai_upscale.py:L5-L28]
- tests/test_restoration_ai_upscale.py#UpscaleTests.test_full_resolution_png_export [tests/test_restoration_ai_upscale.py:L103-L118] --calls (inferred)--> src/archivia/restoration_ai_upscale.py#prepare_upscale [src/archivia/restoration_ai_upscale.py:L5-L28]
- tests/test_restoration_ai_upscale.py#UpscaleTests.test_protection_alpha_and_independent_session [tests/test_restoration_ai_upscale.py:L73-L93] --calls (inferred)--> src/archivia/restoration_ai_upscale.py#prepare_upscale [src/archivia/restoration_ai_upscale.py:L5-L28]
- tests/test_restoration_ai_upscale.py#UpscaleTests.test_wrong_dimensions_and_mask [tests/test_restoration_ai_upscale.py:L95-L101] --calls (inferred)--> src/archivia/restoration_ai_upscale.py#prepare_upscale [src/archivia/restoration_ai_upscale.py:L5-L28]
