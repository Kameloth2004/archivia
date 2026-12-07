# src/archivia/restoration_ai_blend.py

## Símbolos

- src/archivia/restoration_ai_blend.py [src/archivia/restoration_ai_blend.py:L1-L24]
- src/archivia/restoration_ai_blend.py#blend_ai_result [src/archivia/restoration_ai_blend.py:L5-L23]

## Relações de saída

- src/archivia/restoration_ai_blend.py [src/archivia/restoration_ai_blend.py:L1-L24] --contains (extracted)--> src/archivia/restoration_ai_blend.py#blend_ai_result [src/archivia/restoration_ai_blend.py:L5-L23]
- src/archivia/restoration_ai_blend.py [src/archivia/restoration_ai_blend.py:L1-L24] --imports (extracted)--> .restoration_masks [referência não resolvida]
- src/archivia/restoration_ai_blend.py#blend_ai_result [src/archivia/restoration_ai_blend.py:L5-L23] --calls (inferred)--> src/archivia/restoration_masks.py#preserve_protected [src/archivia/restoration_masks.py:L94-L104]

## Relações de entrada

- src/archivia/gui_restoration.py#RestorationDialog._compose_ai_preview [src/archivia/gui_restoration.py:L1208-L1230] --calls (inferred)--> src/archivia/restoration_ai_blend.py#blend_ai_result [src/archivia/restoration_ai_blend.py:L5-L23]
- src/archivia/gui_restoration.py#RestorationDialog._run_kandinsky.operation [src/archivia/gui_restoration.py:L1056-L1080] --calls (inferred)--> src/archivia/restoration_ai_blend.py#blend_ai_result [src/archivia/restoration_ai_blend.py:L5-L23]
- src/archivia/restoration_ai_blend.py [src/archivia/restoration_ai_blend.py:L1-L24] --contains (extracted)--> src/archivia/restoration_ai_blend.py#blend_ai_result [src/archivia/restoration_ai_blend.py:L5-L23]
- tests/test_restoration_ai_blend.py#BlendTests.test_endpoints_and_midpoint [tests/test_restoration_ai_blend.py:L18-L23] --calls (inferred)--> src/archivia/restoration_ai_blend.py#blend_ai_result [src/archivia/restoration_ai_blend.py:L5-L23]
- tests/test_restoration_ai_blend.py#BlendTests.test_invalid_arguments [tests/test_restoration_ai_blend.py:L50-L59] --calls (inferred)--> src/archivia/restoration_ai_blend.py#blend_ai_result [src/archivia/restoration_ai_blend.py:L5-L23]
- tests/test_restoration_ai_blend.py#BlendTests.test_not_cumulative [tests/test_restoration_ai_blend.py:L25-L31] --calls (inferred)--> src/archivia/restoration_ai_blend.py#blend_ai_result [src/archivia/restoration_ai_blend.py:L5-L23]
- tests/test_restoration_ai_blend.py#BlendTests.test_protection [tests/test_restoration_ai_blend.py:L42-L48] --calls (inferred)--> src/archivia/restoration_ai_blend.py#blend_ai_result [src/archivia/restoration_ai_blend.py:L5-L23]
- tests/test_restoration_ai_blend.py#BlendTests.test_rgba_and_invisible_pixels [tests/test_restoration_ai_blend.py:L33-L40] --calls (inferred)--> src/archivia/restoration_ai_blend.py#blend_ai_result [src/archivia/restoration_ai_blend.py:L5-L23]
- tests/test_restoration_ai_blend.py#BlendTests.test_rounding_and_extremes [tests/test_restoration_ai_blend.py:L61-L65] --calls (inferred)--> src/archivia/restoration_ai_blend.py#blend_ai_result [src/archivia/restoration_ai_blend.py:L5-L23]
