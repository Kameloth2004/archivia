# src/archivia/restoration_ai_harmonize.py

## Símbolos

- src/archivia/restoration_ai_harmonize.py [src/archivia/restoration_ai_harmonize.py:L1-L115]
- src/archivia/restoration_ai_harmonize.py#harmonize_local [src/archivia/restoration_ai_harmonize.py:L10-L114]

## Relações de saída

- src/archivia/restoration_ai_harmonize.py [src/archivia/restoration_ai_harmonize.py:L1-L115] --contains (extracted)--> src/archivia/restoration_ai_harmonize.py#harmonize_local [src/archivia/restoration_ai_harmonize.py:L10-L114]
- src/archivia/restoration_ai_harmonize.py [src/archivia/restoration_ai_harmonize.py:L1-L115] --imports (extracted)--> .restoration_ai [referência não resolvida]
- src/archivia/restoration_ai_harmonize.py [src/archivia/restoration_ai_harmonize.py:L1-L115] --imports (extracted)--> cv2 [referência não resolvida]

## Relações de entrada

- src/archivia/gui_restoration.py#RestorationDialog._refresh_harmony.operation [src/archivia/gui_restoration.py:L1182-L1188] --calls (inferred)--> src/archivia/restoration_ai_harmonize.py#harmonize_local [src/archivia/restoration_ai_harmonize.py:L10-L114]
- src/archivia/restoration_ai_harmonize.py [src/archivia/restoration_ai_harmonize.py:L1-L115] --contains (extracted)--> src/archivia/restoration_ai_harmonize.py#harmonize_local [src/archivia/restoration_ai_harmonize.py:L10-L114]
- tests/test_gui_restoration_harmony.py#HarmonyGuiTests.expected [tests/test_gui_restoration_harmony.py:L82-L86] --calls (inferred)--> src/archivia/restoration_ai_harmonize.py#harmonize_local [src/archivia/restoration_ai_harmonize.py:L10-L114]
- tests/test_restoration_ai_harmonize.py#HarmonizationTests.test_alpha_and_transparent_pixels [tests/test_restoration_ai_harmonize.py:L72-L80] --calls (inferred)--> src/archivia/restoration_ai_harmonize.py#harmonize_local [src/archivia/restoration_ai_harmonize.py:L10-L114]
- tests/test_restoration_ai_harmonize.py#HarmonizationTests.test_corrects_cast_and_preserves_input_and_exterior [tests/test_restoration_ai_harmonize.py:L26-L41] --calls (inferred)--> src/archivia/restoration_ai_harmonize.py#harmonize_local [src/archivia/restoration_ai_harmonize.py:L10-L114]
- tests/test_restoration_ai_harmonize.py#HarmonizationTests.test_empty_and_edge_mask [tests/test_restoration_ai_harmonize.py:L142-L153] --calls (inferred)--> src/archivia/restoration_ai_harmonize.py#harmonize_local [src/archivia/restoration_ai_harmonize.py:L10-L114]
- tests/test_restoration_ai_harmonize.py#HarmonizationTests.test_exclusion_prevents_biased_reference [tests/test_restoration_ai_harmonize.py:L90-L103] --calls (inferred)--> src/archivia/restoration_ai_harmonize.py#harmonize_local [src/archivia/restoration_ai_harmonize.py:L10-L114]
- tests/test_restoration_ai_harmonize.py#HarmonizationTests.test_fragmentation_guard_precedes_component_statistics [tests/test_restoration_ai_harmonize.py:L130-L140] --calls (inferred)--> src/archivia/restoration_ai_harmonize.py#harmonize_local [src/archivia/restoration_ai_harmonize.py:L10-L114]
- tests/test_restoration_ai_harmonize.py#HarmonizationTests.test_invalid_inputs [tests/test_restoration_ai_harmonize.py:L155-L167] --calls (inferred)--> src/archivia/restoration_ai_harmonize.py#harmonize_local [src/archivia/restoration_ai_harmonize.py:L10-L114]
- tests/test_restoration_ai_harmonize.py#HarmonizationTests.test_large_component_and_budget_preserve_raw [tests/test_restoration_ai_harmonize.py:L122-L128] --calls (inferred)--> src/archivia/restoration_ai_harmonize.py#harmonize_local [src/archivia/restoration_ai_harmonize.py:L10-L114]
- tests/test_restoration_ai_harmonize.py#HarmonizationTests.test_luminance_and_chroma_independent [tests/test_restoration_ai_harmonize.py:L57-L70] --calls (inferred)--> src/archivia/restoration_ai_harmonize.py#harmonize_local [src/archivia/restoration_ai_harmonize.py:L10-L114]
- tests/test_restoration_ai_harmonize.py#HarmonizationTests.test_reference_exclusion_and_no_context [tests/test_restoration_ai_harmonize.py:L82-L88] --calls (inferred)--> src/archivia/restoration_ai_harmonize.py#harmonize_local [src/archivia/restoration_ai_harmonize.py:L10-L114]
- tests/test_restoration_ai_harmonize.py#HarmonizationTests.test_separate_regions_and_texture [tests/test_restoration_ai_harmonize.py:L105-L120] --calls (inferred)--> src/archivia/restoration_ai_harmonize.py#harmonize_local [src/archivia/restoration_ai_harmonize.py:L10-L114]
- tests/test_restoration_ai_harmonize.py#HarmonizationTests.test_strength_zero_and_disabled_channels [tests/test_restoration_ai_harmonize.py:L43-L55] --calls (inferred)--> src/archivia/restoration_ai_harmonize.py#harmonize_local [src/archivia/restoration_ai_harmonize.py:L10-L114]
