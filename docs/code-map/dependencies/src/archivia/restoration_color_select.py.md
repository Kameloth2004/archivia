# src/archivia/restoration_color_select.py

## Símbolos

- src/archivia/restoration_color_select.py [src/archivia/restoration_color_select.py:L1-L65]
- src/archivia/restoration_color_select.py#merge_selection [src/archivia/restoration_color_select.py:L50-L64]
- src/archivia/restoration_color_select.py#select_color [src/archivia/restoration_color_select.py:L5-L47]

## Relações de saída

- src/archivia/restoration_color_select.py [src/archivia/restoration_color_select.py:L1-L65] --contains (extracted)--> src/archivia/restoration_color_select.py#merge_selection [src/archivia/restoration_color_select.py:L50-L64]
- src/archivia/restoration_color_select.py [src/archivia/restoration_color_select.py:L1-L65] --contains (extracted)--> src/archivia/restoration_color_select.py#select_color [src/archivia/restoration_color_select.py:L5-L47]
- src/archivia/restoration_color_select.py [src/archivia/restoration_color_select.py:L1-L65] --imports (extracted)--> cv2 [referência não resolvida]
- src/archivia/restoration_color_select.py [src/archivia/restoration_color_select.py:L1-L65] --imports (extracted)--> math [referência não resolvida]

## Relações de entrada

- src/archivia/gui_restoration.py#RestorationDialog._edit_color_sample [src/archivia/gui_restoration.py:L1933-L1975] --calls (inferred)--> src/archivia/restoration_color_select.py#merge_selection [src/archivia/restoration_color_select.py:L50-L64]
- src/archivia/gui_restoration.py#RestorationDialog._edit_color_sample [src/archivia/gui_restoration.py:L1933-L1975] --calls (inferred)--> src/archivia/restoration_color_select.py#select_color [src/archivia/restoration_color_select.py:L5-L47]
- src/archivia/restoration_color_select.py [src/archivia/restoration_color_select.py:L1-L65] --contains (extracted)--> src/archivia/restoration_color_select.py#merge_selection [src/archivia/restoration_color_select.py:L50-L64]
- src/archivia/restoration_color_select.py [src/archivia/restoration_color_select.py:L1-L65] --contains (extracted)--> src/archivia/restoration_color_select.py#select_color [src/archivia/restoration_color_select.py:L5-L47]
- tests/test_restoration_color_select.py#ColorSelectionTests.test_disconnected [tests/test_restoration_color_select.py:L28-L30] --calls (inferred)--> src/archivia/restoration_color_select.py#select_color [src/archivia/restoration_color_select.py:L5-L47]
- tests/test_restoration_color_select.py#ColorSelectionTests.test_exact_connected [tests/test_restoration_color_select.py:L22-L26] --calls (inferred)--> src/archivia/restoration_color_select.py#select_color [src/archivia/restoration_color_select.py:L5-L47]
- tests/test_restoration_color_select.py#ColorSelectionTests.test_invalid_parameters [tests/test_restoration_color_select.py:L73-L82] --calls (inferred)--> src/archivia/restoration_color_select.py#merge_selection [src/archivia/restoration_color_select.py:L50-L64]
- tests/test_restoration_color_select.py#ColorSelectionTests.test_invalid_parameters [tests/test_restoration_color_select.py:L73-L82] --calls (inferred)--> src/archivia/restoration_color_select.py#select_color [src/archivia/restoration_color_select.py:L5-L47]
- tests/test_restoration_color_select.py#ColorSelectionTests.test_no_input_mutation_and_merge_history [tests/test_restoration_color_select.py:L55-L71] --calls (inferred)--> src/archivia/restoration_color_select.py#merge_selection [src/archivia/restoration_color_select.py:L50-L64]
- tests/test_restoration_color_select.py#ColorSelectionTests.test_no_input_mutation_and_merge_history [tests/test_restoration_color_select.py:L55-L71] --calls (inferred)--> src/archivia/restoration_color_select.py#select_color [src/archivia/restoration_color_select.py:L5-L47]
- tests/test_restoration_color_select.py#ColorSelectionTests.test_radius_and_edges [tests/test_restoration_color_select.py:L38-L43] --calls (inferred)--> src/archivia/restoration_color_select.py#select_color [src/archivia/restoration_color_select.py:L5-L47]
- tests/test_restoration_color_select.py#ColorSelectionTests.test_tolerance_and_fixed_seed [tests/test_restoration_color_select.py:L32-L36] --calls (inferred)--> src/archivia/restoration_color_select.py#select_color [src/archivia/restoration_color_select.py:L5-L47]
- tests/test_restoration_color_select.py#ColorSelectionTests.test_transparency_blocks_connectivity [tests/test_restoration_color_select.py:L45-L53] --calls (inferred)--> src/archivia/restoration_color_select.py#select_color [src/archivia/restoration_color_select.py:L5-L47]
