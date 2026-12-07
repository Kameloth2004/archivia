# src/archivia/restoration_ai_lama_masks.py

## Símbolos

- src/archivia/restoration_ai_lama_masks.py [src/archivia/restoration_ai_lama_masks.py:L1-L85]
- src/archivia/restoration_ai_lama_masks.py#compose_inpainting [src/archivia/restoration_ai_lama_masks.py:L49-L84]
- src/archivia/restoration_ai_lama_masks.py#context_bounds [src/archivia/restoration_ai_lama_masks.py:L33-L46]
- src/archivia/restoration_ai_lama_masks.py#prepare_mask [src/archivia/restoration_ai_lama_masks.py:L5-L30]

## Relações de saída

- src/archivia/restoration_ai_lama_masks.py [src/archivia/restoration_ai_lama_masks.py:L1-L85] --contains (extracted)--> src/archivia/restoration_ai_lama_masks.py#compose_inpainting [src/archivia/restoration_ai_lama_masks.py:L49-L84]
- src/archivia/restoration_ai_lama_masks.py [src/archivia/restoration_ai_lama_masks.py:L1-L85] --contains (extracted)--> src/archivia/restoration_ai_lama_masks.py#context_bounds [src/archivia/restoration_ai_lama_masks.py:L33-L46]
- src/archivia/restoration_ai_lama_masks.py [src/archivia/restoration_ai_lama_masks.py:L1-L85] --contains (extracted)--> src/archivia/restoration_ai_lama_masks.py#prepare_mask [src/archivia/restoration_ai_lama_masks.py:L5-L30]
- src/archivia/restoration_ai_lama_masks.py [src/archivia/restoration_ai_lama_masks.py:L1-L85] --imports (extracted)--> .restoration_ai [referência não resolvida]
- src/archivia/restoration_ai_lama_masks.py [src/archivia/restoration_ai_lama_masks.py:L1-L85] --imports (extracted)--> cv2 [referência não resolvida]

## Relações de entrada

- src/archivia/gui_restoration.py#RestorationDialog._compose_ai_preview [src/archivia/gui_restoration.py:L1200-L1222] --calls (inferred)--> src/archivia/restoration_ai_lama_masks.py#compose_inpainting [src/archivia/restoration_ai_lama_masks.py:L49-L84]
- src/archivia/gui_restoration.py#RestorationDialog._run_lama [src/archivia/gui_restoration.py:L951-L1015] --calls (inferred)--> src/archivia/restoration_ai_lama_masks.py#prepare_mask [src/archivia/restoration_ai_lama_masks.py:L5-L30]
- src/archivia/gui_restoration.py#RestorationDialog._run_lama.operation [src/archivia/gui_restoration.py:L990-L1012] --calls (inferred)--> src/archivia/restoration_ai_lama_masks.py#compose_inpainting [src/archivia/restoration_ai_lama_masks.py:L49-L84]
- src/archivia/restoration_ai_lama_masks.py [src/archivia/restoration_ai_lama_masks.py:L1-L85] --contains (extracted)--> src/archivia/restoration_ai_lama_masks.py#compose_inpainting [src/archivia/restoration_ai_lama_masks.py:L49-L84]
- src/archivia/restoration_ai_lama_masks.py [src/archivia/restoration_ai_lama_masks.py:L1-L85] --contains (extracted)--> src/archivia/restoration_ai_lama_masks.py#context_bounds [src/archivia/restoration_ai_lama_masks.py:L33-L46]
- src/archivia/restoration_ai_lama_masks.py [src/archivia/restoration_ai_lama_masks.py:L1-L85] --contains (extracted)--> src/archivia/restoration_ai_lama_masks.py#prepare_mask [src/archivia/restoration_ai_lama_masks.py:L5-L30]
- src/archivia/restoration_ai_lama_provider.py#LamaProvider.run [src/archivia/restoration_ai_lama_provider.py:L66-L152] --calls (inferred)--> src/archivia/restoration_ai_lama_masks.py#context_bounds [src/archivia/restoration_ai_lama_masks.py:L33-L46]
- tests/test_gui_restoration_harmony.py#HarmonyGuiTests.expected [tests/test_gui_restoration_harmony.py:L82-L86] --calls (inferred)--> src/archivia/restoration_ai_lama_masks.py#compose_inpainting [src/archivia/restoration_ai_lama_masks.py:L49-L84]
- tests/test_gui_restoration_harmony.py#HarmonyGuiTests.load_preview [tests/test_gui_restoration_harmony.py:L58-L71] --calls (inferred)--> src/archivia/restoration_ai_lama_masks.py#compose_inpainting [src/archivia/restoration_ai_lama_masks.py:L49-L84]
- tests/test_restoration_ai_lama.py#Masks.test_context [tests/test_restoration_ai_lama.py:L94-L102] --calls (inferred)--> src/archivia/restoration_ai_lama_masks.py#context_bounds [src/archivia/restoration_ai_lama_masks.py:L33-L46]
- tests/test_restoration_ai_lama.py#Masks.test_expansion_protection_alpha [tests/test_restoration_ai_lama.py:L77-L83] --calls (inferred)--> src/archivia/restoration_ai_lama_masks.py#prepare_mask [src/archivia/restoration_ai_lama_masks.py:L5-L30]
- tests/test_restoration_ai_lama.py#Masks.test_intensity_feather_external_and_alpha [tests/test_restoration_ai_lama.py:L104-L120] --calls (inferred)--> src/archivia/restoration_ai_lama_masks.py#compose_inpainting [src/archivia/restoration_ai_lama_masks.py:L49-L84]
- tests/test_restoration_ai_lama.py#Masks.test_intensity_feather_external_and_alpha [tests/test_restoration_ai_lama.py:L104-L120] --calls (inferred)--> src/archivia/restoration_ai_lama_masks.py#prepare_mask [src/archivia/restoration_ai_lama_masks.py:L5-L30]
- tests/test_restoration_ai_lama.py#Masks.test_reject_empty_and_full [tests/test_restoration_ai_lama.py:L85-L92] --calls (inferred)--> src/archivia/restoration_ai_lama_masks.py#prepare_mask [src/archivia/restoration_ai_lama_masks.py:L5-L30]
