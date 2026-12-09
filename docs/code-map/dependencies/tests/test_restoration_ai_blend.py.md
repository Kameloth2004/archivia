# tests/test_restoration_ai_blend.py

## Símbolos

- tests/test_restoration_ai_blend.py [tests/test_restoration_ai_blend.py:L1-L66]
- tests/test_restoration_ai_blend.py#BlendTests [tests/test_restoration_ai_blend.py:L13-L65]
- tests/test_restoration_ai_blend.py#BlendTests.setUp [tests/test_restoration_ai_blend.py:L14-L16]
- tests/test_restoration_ai_blend.py#BlendTests.test_endpoints_and_midpoint [tests/test_restoration_ai_blend.py:L18-L23]
- tests/test_restoration_ai_blend.py#BlendTests.test_invalid_arguments [tests/test_restoration_ai_blend.py:L50-L59]
- tests/test_restoration_ai_blend.py#BlendTests.test_not_cumulative [tests/test_restoration_ai_blend.py:L25-L31]
- tests/test_restoration_ai_blend.py#BlendTests.test_protection [tests/test_restoration_ai_blend.py:L42-L48]
- tests/test_restoration_ai_blend.py#BlendTests.test_rgba_and_invisible_pixels [tests/test_restoration_ai_blend.py:L33-L40]
- tests/test_restoration_ai_blend.py#BlendTests.test_rounding_and_extremes [tests/test_restoration_ai_blend.py:L61-L65]

## Relações de saída

- tests/test_restoration_ai_blend.py [tests/test_restoration_ai_blend.py:L1-L66] --contains (extracted)--> tests/test_restoration_ai_blend.py#BlendTests [tests/test_restoration_ai_blend.py:L13-L65]
- tests/test_restoration_ai_blend.py [tests/test_restoration_ai_blend.py:L1-L66] --imports (extracted)--> archivia.restoration_ai_blend [referência não resolvida]
- tests/test_restoration_ai_blend.py [tests/test_restoration_ai_blend.py:L1-L66] --imports (extracted)--> unittest [referência não resolvida]
- tests/test_restoration_ai_blend.py#BlendTests [tests/test_restoration_ai_blend.py:L13-L65] --contains (extracted)--> tests/test_restoration_ai_blend.py#BlendTests.setUp [tests/test_restoration_ai_blend.py:L14-L16]
- tests/test_restoration_ai_blend.py#BlendTests [tests/test_restoration_ai_blend.py:L13-L65] --contains (extracted)--> tests/test_restoration_ai_blend.py#BlendTests.test_endpoints_and_midpoint [tests/test_restoration_ai_blend.py:L18-L23]
- tests/test_restoration_ai_blend.py#BlendTests [tests/test_restoration_ai_blend.py:L13-L65] --contains (extracted)--> tests/test_restoration_ai_blend.py#BlendTests.test_invalid_arguments [tests/test_restoration_ai_blend.py:L50-L59]
- tests/test_restoration_ai_blend.py#BlendTests [tests/test_restoration_ai_blend.py:L13-L65] --contains (extracted)--> tests/test_restoration_ai_blend.py#BlendTests.test_not_cumulative [tests/test_restoration_ai_blend.py:L25-L31]
- tests/test_restoration_ai_blend.py#BlendTests [tests/test_restoration_ai_blend.py:L13-L65] --contains (extracted)--> tests/test_restoration_ai_blend.py#BlendTests.test_protection [tests/test_restoration_ai_blend.py:L42-L48]
- tests/test_restoration_ai_blend.py#BlendTests [tests/test_restoration_ai_blend.py:L13-L65] --contains (extracted)--> tests/test_restoration_ai_blend.py#BlendTests.test_rgba_and_invisible_pixels [tests/test_restoration_ai_blend.py:L33-L40]
- tests/test_restoration_ai_blend.py#BlendTests [tests/test_restoration_ai_blend.py:L13-L65] --contains (extracted)--> tests/test_restoration_ai_blend.py#BlendTests.test_rounding_and_extremes [tests/test_restoration_ai_blend.py:L61-L65]
- tests/test_restoration_ai_blend.py#BlendTests.test_endpoints_and_midpoint [tests/test_restoration_ai_blend.py:L18-L23] --calls (inferred)--> src/archivia/restoration_ai_blend.py#blend_ai_result [src/archivia/restoration_ai_blend.py:L5-L23]
- tests/test_restoration_ai_blend.py#BlendTests.test_invalid_arguments [tests/test_restoration_ai_blend.py:L50-L59] --calls (inferred)--> src/archivia/restoration_ai_blend.py#blend_ai_result [src/archivia/restoration_ai_blend.py:L5-L23]
- tests/test_restoration_ai_blend.py#BlendTests.test_not_cumulative [tests/test_restoration_ai_blend.py:L25-L31] --calls (inferred)--> src/archivia/restoration_ai_blend.py#blend_ai_result [src/archivia/restoration_ai_blend.py:L5-L23]
- tests/test_restoration_ai_blend.py#BlendTests.test_protection [tests/test_restoration_ai_blend.py:L42-L48] --calls (inferred)--> src/archivia/restoration_ai_blend.py#blend_ai_result [src/archivia/restoration_ai_blend.py:L5-L23]
- tests/test_restoration_ai_blend.py#BlendTests.test_rgba_and_invisible_pixels [tests/test_restoration_ai_blend.py:L33-L40] --calls (inferred)--> src/archivia/restoration_ai_blend.py#blend_ai_result [src/archivia/restoration_ai_blend.py:L5-L23]
- tests/test_restoration_ai_blend.py#BlendTests.test_rounding_and_extremes [tests/test_restoration_ai_blend.py:L61-L65] --calls (inferred)--> src/archivia/restoration_ai_blend.py#blend_ai_result [src/archivia/restoration_ai_blend.py:L5-L23]

## Relações de entrada

- tests/test_restoration_ai_blend.py [tests/test_restoration_ai_blend.py:L1-L66] --contains (extracted)--> tests/test_restoration_ai_blend.py#BlendTests [tests/test_restoration_ai_blend.py:L13-L65]
- tests/test_restoration_ai_blend.py#BlendTests [tests/test_restoration_ai_blend.py:L13-L65] --contains (extracted)--> tests/test_restoration_ai_blend.py#BlendTests.setUp [tests/test_restoration_ai_blend.py:L14-L16]
- tests/test_restoration_ai_blend.py#BlendTests [tests/test_restoration_ai_blend.py:L13-L65] --contains (extracted)--> tests/test_restoration_ai_blend.py#BlendTests.test_endpoints_and_midpoint [tests/test_restoration_ai_blend.py:L18-L23]
- tests/test_restoration_ai_blend.py#BlendTests [tests/test_restoration_ai_blend.py:L13-L65] --contains (extracted)--> tests/test_restoration_ai_blend.py#BlendTests.test_invalid_arguments [tests/test_restoration_ai_blend.py:L50-L59]
- tests/test_restoration_ai_blend.py#BlendTests [tests/test_restoration_ai_blend.py:L13-L65] --contains (extracted)--> tests/test_restoration_ai_blend.py#BlendTests.test_not_cumulative [tests/test_restoration_ai_blend.py:L25-L31]
- tests/test_restoration_ai_blend.py#BlendTests [tests/test_restoration_ai_blend.py:L13-L65] --contains (extracted)--> tests/test_restoration_ai_blend.py#BlendTests.test_protection [tests/test_restoration_ai_blend.py:L42-L48]
- tests/test_restoration_ai_blend.py#BlendTests [tests/test_restoration_ai_blend.py:L13-L65] --contains (extracted)--> tests/test_restoration_ai_blend.py#BlendTests.test_rgba_and_invisible_pixels [tests/test_restoration_ai_blend.py:L33-L40]
- tests/test_restoration_ai_blend.py#BlendTests [tests/test_restoration_ai_blend.py:L13-L65] --contains (extracted)--> tests/test_restoration_ai_blend.py#BlendTests.test_rounding_and_extremes [tests/test_restoration_ai_blend.py:L61-L65]
