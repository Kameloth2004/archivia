# tests/test_periodic_measure_vectorized.py

## Símbolos

- tests/test_periodic_measure_vectorized.py [tests/test_periodic_measure_vectorized.py:L1-L74]
- tests/test_periodic_measure_vectorized.py#VectorizedMeasureTests [tests/test_periodic_measure_vectorized.py:L13-L73]
- tests/test_periodic_measure_vectorized.py#VectorizedMeasureTests.test_exact_parity [tests/test_periodic_measure_vectorized.py:L14-L30]
- tests/test_periodic_measure_vectorized.py#VectorizedMeasureTests.test_insufficient_cycles [tests/test_periodic_measure_vectorized.py:L38-L40]
- tests/test_periodic_measure_vectorized.py#VectorizedMeasureTests.test_integrated_diagnostic_and_preview [tests/test_periodic_measure_vectorized.py:L43-L73]
- tests/test_periodic_measure_vectorized.py#VectorizedMeasureTests.test_unequal_cycle_counts [tests/test_periodic_measure_vectorized.py:L32-L36]

## Relações de saída

- tests/test_periodic_measure_vectorized.py [tests/test_periodic_measure_vectorized.py:L1-L74] --contains (extracted)--> tests/test_periodic_measure_vectorized.py#VectorizedMeasureTests [tests/test_periodic_measure_vectorized.py:L13-L73]
- tests/test_periodic_measure_vectorized.py [tests/test_periodic_measure_vectorized.py:L1-L74] --imports (extracted)--> archivia [referência não resolvida]
- tests/test_periodic_measure_vectorized.py [tests/test_periodic_measure_vectorized.py:L1-L74] --imports (extracted)--> archivia.restoration_band_correct_profile [referência não resolvida]
- tests/test_periodic_measure_vectorized.py [tests/test_periodic_measure_vectorized.py:L1-L74] --imports (extracted)--> archivia.restoration_band_profile [referência não resolvida]
- tests/test_periodic_measure_vectorized.py [tests/test_periodic_measure_vectorized.py:L1-L74] --imports (extracted)--> math [referência não resolvida]
- tests/test_periodic_measure_vectorized.py [tests/test_periodic_measure_vectorized.py:L1-L74] --imports (extracted)--> unittest [referência não resolvida]
- tests/test_periodic_measure_vectorized.py [tests/test_periodic_measure_vectorized.py:L1-L74] --imports (extracted)--> unittest.mock [referência não resolvida]
- tests/test_periodic_measure_vectorized.py#VectorizedMeasureTests [tests/test_periodic_measure_vectorized.py:L13-L73] --contains (extracted)--> tests/test_periodic_measure_vectorized.py#VectorizedMeasureTests.test_exact_parity [tests/test_periodic_measure_vectorized.py:L14-L30]
- tests/test_periodic_measure_vectorized.py#VectorizedMeasureTests [tests/test_periodic_measure_vectorized.py:L13-L73] --contains (extracted)--> tests/test_periodic_measure_vectorized.py#VectorizedMeasureTests.test_insufficient_cycles [tests/test_periodic_measure_vectorized.py:L38-L40]
- tests/test_periodic_measure_vectorized.py#VectorizedMeasureTests [tests/test_periodic_measure_vectorized.py:L13-L73] --contains (extracted)--> tests/test_periodic_measure_vectorized.py#VectorizedMeasureTests.test_integrated_diagnostic_and_preview [tests/test_periodic_measure_vectorized.py:L43-L73]
- tests/test_periodic_measure_vectorized.py#VectorizedMeasureTests [tests/test_periodic_measure_vectorized.py:L13-L73] --contains (extracted)--> tests/test_periodic_measure_vectorized.py#VectorizedMeasureTests.test_unequal_cycle_counts [tests/test_periodic_measure_vectorized.py:L32-L36]
- tests/test_periodic_measure_vectorized.py#VectorizedMeasureTests.test_exact_parity [tests/test_periodic_measure_vectorized.py:L14-L30] --calls (inferred)--> src/archivia/restoration_band_profile.py#_measure [src/archivia/restoration_band_profile.py:L47-L91]
- tests/test_periodic_measure_vectorized.py#VectorizedMeasureTests.test_exact_parity [tests/test_periodic_measure_vectorized.py:L14-L30] --calls (inferred)--> src/archivia/restoration_band_profile.py#_measure_vectorized [src/archivia/restoration_band_profile.py:L94-L139]
- tests/test_periodic_measure_vectorized.py#VectorizedMeasureTests.test_insufficient_cycles [tests/test_periodic_measure_vectorized.py:L38-L40] --calls (inferred)--> src/archivia/restoration_band_profile.py#_measure_vectorized [src/archivia/restoration_band_profile.py:L94-L139]
- tests/test_periodic_measure_vectorized.py#VectorizedMeasureTests.test_integrated_diagnostic_and_preview [tests/test_periodic_measure_vectorized.py:L43-L73] --calls (inferred)--> src/archivia/restoration_band_correct_profile.py#preview_periodic_profile_correction [src/archivia/restoration_band_correct_profile.py:L9-L168]
- tests/test_periodic_measure_vectorized.py#VectorizedMeasureTests.test_unequal_cycle_counts [tests/test_periodic_measure_vectorized.py:L32-L36] --calls (inferred)--> src/archivia/restoration_band_profile.py#_measure [src/archivia/restoration_band_profile.py:L47-L91]
- tests/test_periodic_measure_vectorized.py#VectorizedMeasureTests.test_unequal_cycle_counts [tests/test_periodic_measure_vectorized.py:L32-L36] --calls (inferred)--> src/archivia/restoration_band_profile.py#_measure_vectorized [src/archivia/restoration_band_profile.py:L94-L139]

## Relações de entrada

- tests/test_periodic_measure_vectorized.py [tests/test_periodic_measure_vectorized.py:L1-L74] --contains (extracted)--> tests/test_periodic_measure_vectorized.py#VectorizedMeasureTests [tests/test_periodic_measure_vectorized.py:L13-L73]
- tests/test_periodic_measure_vectorized.py#VectorizedMeasureTests [tests/test_periodic_measure_vectorized.py:L13-L73] --contains (extracted)--> tests/test_periodic_measure_vectorized.py#VectorizedMeasureTests.test_exact_parity [tests/test_periodic_measure_vectorized.py:L14-L30]
- tests/test_periodic_measure_vectorized.py#VectorizedMeasureTests [tests/test_periodic_measure_vectorized.py:L13-L73] --contains (extracted)--> tests/test_periodic_measure_vectorized.py#VectorizedMeasureTests.test_insufficient_cycles [tests/test_periodic_measure_vectorized.py:L38-L40]
- tests/test_periodic_measure_vectorized.py#VectorizedMeasureTests [tests/test_periodic_measure_vectorized.py:L13-L73] --contains (extracted)--> tests/test_periodic_measure_vectorized.py#VectorizedMeasureTests.test_integrated_diagnostic_and_preview [tests/test_periodic_measure_vectorized.py:L43-L73]
- tests/test_periodic_measure_vectorized.py#VectorizedMeasureTests [tests/test_periodic_measure_vectorized.py:L13-L73] --contains (extracted)--> tests/test_periodic_measure_vectorized.py#VectorizedMeasureTests.test_unequal_cycle_counts [tests/test_periodic_measure_vectorized.py:L32-L36]
