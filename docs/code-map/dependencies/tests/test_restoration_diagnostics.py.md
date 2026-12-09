# tests/test_restoration_diagnostics.py

## Símbolos

- tests/test_restoration_diagnostics.py [tests/test_restoration_diagnostics.py:L1-L46]
- tests/test_restoration_diagnostics.py#DifferenceTests [tests/test_restoration_diagnostics.py:L22-L45]
- tests/test_restoration_diagnostics.py#DifferenceTests.test_rgb_change [tests/test_restoration_diagnostics.py:L23-L30]
- tests/test_restoration_diagnostics.py#DifferenceTests.test_rgba_ignores_hidden_pixels [tests/test_restoration_diagnostics.py:L32-L39]
- tests/test_restoration_diagnostics.py#DifferenceTests.test_zero_and_invalid_shape [tests/test_restoration_diagnostics.py:L41-L45]
- tests/test_restoration_diagnostics.py#PeriodTests [tests/test_restoration_diagnostics.py:L10-L18]
- tests/test_restoration_diagnostics.py#PeriodTests.test_count_includes_endpoints [tests/test_restoration_diagnostics.py:L11-L13]
- tests/test_restoration_diagnostics.py#PeriodTests.test_invalid_measurements [tests/test_restoration_diagnostics.py:L15-L18]

## Relações de saída

- tests/test_restoration_diagnostics.py [tests/test_restoration_diagnostics.py:L1-L46] --contains (extracted)--> tests/test_restoration_diagnostics.py#DifferenceTests [tests/test_restoration_diagnostics.py:L22-L45]
- tests/test_restoration_diagnostics.py [tests/test_restoration_diagnostics.py:L1-L46] --contains (extracted)--> tests/test_restoration_diagnostics.py#PeriodTests [tests/test_restoration_diagnostics.py:L10-L18]
- tests/test_restoration_diagnostics.py [tests/test_restoration_diagnostics.py:L1-L46] --imports (extracted)--> archivia.restoration_diagnostics [referência não resolvida]
- tests/test_restoration_diagnostics.py [tests/test_restoration_diagnostics.py:L1-L46] --imports (extracted)--> unittest [referência não resolvida]
- tests/test_restoration_diagnostics.py#DifferenceTests [tests/test_restoration_diagnostics.py:L22-L45] --contains (extracted)--> tests/test_restoration_diagnostics.py#DifferenceTests.test_rgb_change [tests/test_restoration_diagnostics.py:L23-L30]
- tests/test_restoration_diagnostics.py#DifferenceTests [tests/test_restoration_diagnostics.py:L22-L45] --contains (extracted)--> tests/test_restoration_diagnostics.py#DifferenceTests.test_rgba_ignores_hidden_pixels [tests/test_restoration_diagnostics.py:L32-L39]
- tests/test_restoration_diagnostics.py#DifferenceTests [tests/test_restoration_diagnostics.py:L22-L45] --contains (extracted)--> tests/test_restoration_diagnostics.py#DifferenceTests.test_zero_and_invalid_shape [tests/test_restoration_diagnostics.py:L41-L45]
- tests/test_restoration_diagnostics.py#DifferenceTests.test_rgb_change [tests/test_restoration_diagnostics.py:L23-L30] --calls (inferred)--> src/archivia/restoration_diagnostics.py#preview_difference [src/archivia/restoration_diagnostics.py:L16-L38]
- tests/test_restoration_diagnostics.py#DifferenceTests.test_rgba_ignores_hidden_pixels [tests/test_restoration_diagnostics.py:L32-L39] --calls (inferred)--> src/archivia/restoration_diagnostics.py#preview_difference [src/archivia/restoration_diagnostics.py:L16-L38]
- tests/test_restoration_diagnostics.py#DifferenceTests.test_zero_and_invalid_shape [tests/test_restoration_diagnostics.py:L41-L45] --calls (inferred)--> src/archivia/restoration_diagnostics.py#preview_difference [src/archivia/restoration_diagnostics.py:L16-L38]
- tests/test_restoration_diagnostics.py#PeriodTests [tests/test_restoration_diagnostics.py:L10-L18] --contains (extracted)--> tests/test_restoration_diagnostics.py#PeriodTests.test_count_includes_endpoints [tests/test_restoration_diagnostics.py:L11-L13]
- tests/test_restoration_diagnostics.py#PeriodTests [tests/test_restoration_diagnostics.py:L10-L18] --contains (extracted)--> tests/test_restoration_diagnostics.py#PeriodTests.test_invalid_measurements [tests/test_restoration_diagnostics.py:L15-L18]
- tests/test_restoration_diagnostics.py#PeriodTests.test_count_includes_endpoints [tests/test_restoration_diagnostics.py:L11-L13] --calls (inferred)--> src/archivia/restoration_diagnostics.py#measured_period [src/archivia/restoration_diagnostics.py:L5-L13]
- tests/test_restoration_diagnostics.py#PeriodTests.test_invalid_measurements [tests/test_restoration_diagnostics.py:L15-L18] --calls (inferred)--> src/archivia/restoration_diagnostics.py#measured_period [src/archivia/restoration_diagnostics.py:L5-L13]

## Relações de entrada

- tests/test_restoration_diagnostics.py [tests/test_restoration_diagnostics.py:L1-L46] --contains (extracted)--> tests/test_restoration_diagnostics.py#DifferenceTests [tests/test_restoration_diagnostics.py:L22-L45]
- tests/test_restoration_diagnostics.py [tests/test_restoration_diagnostics.py:L1-L46] --contains (extracted)--> tests/test_restoration_diagnostics.py#PeriodTests [tests/test_restoration_diagnostics.py:L10-L18]
- tests/test_restoration_diagnostics.py#DifferenceTests [tests/test_restoration_diagnostics.py:L22-L45] --contains (extracted)--> tests/test_restoration_diagnostics.py#DifferenceTests.test_rgb_change [tests/test_restoration_diagnostics.py:L23-L30]
- tests/test_restoration_diagnostics.py#DifferenceTests [tests/test_restoration_diagnostics.py:L22-L45] --contains (extracted)--> tests/test_restoration_diagnostics.py#DifferenceTests.test_rgba_ignores_hidden_pixels [tests/test_restoration_diagnostics.py:L32-L39]
- tests/test_restoration_diagnostics.py#DifferenceTests [tests/test_restoration_diagnostics.py:L22-L45] --contains (extracted)--> tests/test_restoration_diagnostics.py#DifferenceTests.test_zero_and_invalid_shape [tests/test_restoration_diagnostics.py:L41-L45]
- tests/test_restoration_diagnostics.py#PeriodTests [tests/test_restoration_diagnostics.py:L10-L18] --contains (extracted)--> tests/test_restoration_diagnostics.py#PeriodTests.test_count_includes_endpoints [tests/test_restoration_diagnostics.py:L11-L13]
- tests/test_restoration_diagnostics.py#PeriodTests [tests/test_restoration_diagnostics.py:L10-L18] --contains (extracted)--> tests/test_restoration_diagnostics.py#PeriodTests.test_invalid_measurements [tests/test_restoration_diagnostics.py:L15-L18]
