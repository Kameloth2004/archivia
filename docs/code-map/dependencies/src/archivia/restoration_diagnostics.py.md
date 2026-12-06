# src/archivia/restoration_diagnostics.py

## Símbolos

- src/archivia/restoration_diagnostics.py [src/archivia/restoration_diagnostics.py:L1-L39]
- src/archivia/restoration_diagnostics.py#measured_period [src/archivia/restoration_diagnostics.py:L5-L13]
- src/archivia/restoration_diagnostics.py#preview_difference [src/archivia/restoration_diagnostics.py:L16-L38]

## Relações de saída

- src/archivia/restoration_diagnostics.py [src/archivia/restoration_diagnostics.py:L1-L39] --contains (extracted)--> src/archivia/restoration_diagnostics.py#measured_period [src/archivia/restoration_diagnostics.py:L5-L13]
- src/archivia/restoration_diagnostics.py [src/archivia/restoration_diagnostics.py:L1-L39] --contains (extracted)--> src/archivia/restoration_diagnostics.py#preview_difference [src/archivia/restoration_diagnostics.py:L16-L38]
- src/archivia/restoration_diagnostics.py [src/archivia/restoration_diagnostics.py:L1-L39] --imports (extracted)--> math [referência não resolvida]

## Relações de entrada

- src/archivia/gui_restoration.py#RestorationDialog._compose_ai_preview [src/archivia/gui_restoration.py:L1196-L1218] --calls (inferred)--> src/archivia/restoration_diagnostics.py#preview_difference [src/archivia/restoration_diagnostics.py:L16-L38]
- src/archivia/gui_restoration.py#RestorationDialog._measure_point [src/archivia/gui_restoration.py:L1264-L1287] --calls (inferred)--> src/archivia/restoration_diagnostics.py#measured_period [src/archivia/restoration_diagnostics.py:L5-L13]
- src/archivia/gui_restoration.py#RestorationDialog._preview.operation [src/archivia/gui_restoration.py:L2507-L2510] --calls (inferred)--> src/archivia/restoration_diagnostics.py#preview_difference [src/archivia/restoration_diagnostics.py:L16-L38]
- src/archivia/gui_restoration.py#RestorationDialog._preview_regional.operation [src/archivia/gui_restoration.py:L1761-L1785] --calls (inferred)--> src/archivia/restoration_diagnostics.py#preview_difference [src/archivia/restoration_diagnostics.py:L16-L38]
- src/archivia/gui_restoration.py#RestorationDialog._preview_regional_profile.operation [src/archivia/gui_restoration.py:L1635-L1655] --calls (inferred)--> src/archivia/restoration_diagnostics.py#preview_difference [src/archivia/restoration_diagnostics.py:L16-L38]
- src/archivia/gui_restoration.py#RestorationDialog._preview_regional_residual.operation [src/archivia/gui_restoration.py:L1508-L1529] --calls (inferred)--> src/archivia/restoration_diagnostics.py#preview_difference [src/archivia/restoration_diagnostics.py:L16-L38]
- src/archivia/gui_restoration.py#RestorationDialog._run_kandinsky.operation [src/archivia/gui_restoration.py:L1044-L1068] --calls (inferred)--> src/archivia/restoration_diagnostics.py#preview_difference [src/archivia/restoration_diagnostics.py:L16-L38]
- src/archivia/gui_restoration.py#RestorationDialog._run_lama.operation [src/archivia/gui_restoration.py:L986-L1008] --calls (inferred)--> src/archivia/restoration_diagnostics.py#preview_difference [src/archivia/restoration_diagnostics.py:L16-L38]
- src/archivia/restoration_diagnostics.py [src/archivia/restoration_diagnostics.py:L1-L39] --contains (extracted)--> src/archivia/restoration_diagnostics.py#measured_period [src/archivia/restoration_diagnostics.py:L5-L13]
- src/archivia/restoration_diagnostics.py [src/archivia/restoration_diagnostics.py:L1-L39] --contains (extracted)--> src/archivia/restoration_diagnostics.py#preview_difference [src/archivia/restoration_diagnostics.py:L16-L38]
- tests/test_gui_restoration_harmony.py#HarmonyGuiTests.load_preview [tests/test_gui_restoration_harmony.py:L58-L71] --calls (inferred)--> src/archivia/restoration_diagnostics.py#preview_difference [src/archivia/restoration_diagnostics.py:L16-L38]
- tests/test_restoration_diagnostics.py#DifferenceTests.test_rgb_change [tests/test_restoration_diagnostics.py:L23-L30] --calls (inferred)--> src/archivia/restoration_diagnostics.py#preview_difference [src/archivia/restoration_diagnostics.py:L16-L38]
- tests/test_restoration_diagnostics.py#DifferenceTests.test_rgba_ignores_hidden_pixels [tests/test_restoration_diagnostics.py:L32-L39] --calls (inferred)--> src/archivia/restoration_diagnostics.py#preview_difference [src/archivia/restoration_diagnostics.py:L16-L38]
- tests/test_restoration_diagnostics.py#DifferenceTests.test_zero_and_invalid_shape [tests/test_restoration_diagnostics.py:L41-L45] --calls (inferred)--> src/archivia/restoration_diagnostics.py#preview_difference [src/archivia/restoration_diagnostics.py:L16-L38]
- tests/test_restoration_diagnostics.py#PeriodTests.test_count_includes_endpoints [tests/test_restoration_diagnostics.py:L11-L13] --calls (inferred)--> src/archivia/restoration_diagnostics.py#measured_period [src/archivia/restoration_diagnostics.py:L5-L13]
- tests/test_restoration_diagnostics.py#PeriodTests.test_invalid_measurements [tests/test_restoration_diagnostics.py:L15-L18] --calls (inferred)--> src/archivia/restoration_diagnostics.py#measured_period [src/archivia/restoration_diagnostics.py:L5-L13]
