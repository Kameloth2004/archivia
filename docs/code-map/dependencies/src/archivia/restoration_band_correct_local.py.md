# src/archivia/restoration_band_correct_local.py

## Símbolos

- src/archivia/restoration_band_correct_local.py [src/archivia/restoration_band_correct_local.py:L1-L202]
- src/archivia/restoration_band_correct_local.py#_axis_weights [src/archivia/restoration_band_correct_local.py:L22-L28]
- src/archivia/restoration_band_correct_local.py#_coefficient_nodes [src/archivia/restoration_band_correct_local.py:L7-L19]
- src/archivia/restoration_band_correct_local.py#_fixed_measurement [src/archivia/restoration_band_correct_local.py:L38-L65]
- src/archivia/restoration_band_correct_local.py#_wave [src/archivia/restoration_band_correct_local.py:L31-L35]
- src/archivia/restoration_band_correct_local.py#preview_local_band_correction [src/archivia/restoration_band_correct_local.py:L68-L201]

## Relações de saída

- src/archivia/restoration_band_correct_local.py [src/archivia/restoration_band_correct_local.py:L1-L202] --contains (extracted)--> src/archivia/restoration_band_correct_local.py#_axis_weights [src/archivia/restoration_band_correct_local.py:L22-L28]
- src/archivia/restoration_band_correct_local.py [src/archivia/restoration_band_correct_local.py:L1-L202] --contains (extracted)--> src/archivia/restoration_band_correct_local.py#_coefficient_nodes [src/archivia/restoration_band_correct_local.py:L7-L19]
- src/archivia/restoration_band_correct_local.py [src/archivia/restoration_band_correct_local.py:L1-L202] --contains (extracted)--> src/archivia/restoration_band_correct_local.py#_fixed_measurement [src/archivia/restoration_band_correct_local.py:L38-L65]
- src/archivia/restoration_band_correct_local.py [src/archivia/restoration_band_correct_local.py:L1-L202] --contains (extracted)--> src/archivia/restoration_band_correct_local.py#_wave [src/archivia/restoration_band_correct_local.py:L31-L35]
- src/archivia/restoration_band_correct_local.py [src/archivia/restoration_band_correct_local.py:L1-L202] --contains (extracted)--> src/archivia/restoration_band_correct_local.py#preview_local_band_correction [src/archivia/restoration_band_correct_local.py:L68-L201]
- src/archivia/restoration_band_correct_local.py [src/archivia/restoration_band_correct_local.py:L1-L202] --imports (extracted)--> .restoration_band_local [referência não resolvida]
- src/archivia/restoration_band_correct_local.py#_fixed_measurement [src/archivia/restoration_band_correct_local.py:L38-L65] --calls (inferred)--> src/archivia/restoration_band_local.py#_local_channel [src/archivia/restoration_band_local.py:L45-L86]
- src/archivia/restoration_band_correct_local.py#_fixed_measurement [src/archivia/restoration_band_correct_local.py:L38-L65] --calls (inferred)--> src/archivia/restoration_band_local.py#_profiles [src/archivia/restoration_band_local.py:L9-L42]
- src/archivia/restoration_band_correct_local.py#preview_local_band_correction [src/archivia/restoration_band_correct_local.py:L68-L201] --calls (extracted)--> src/archivia/restoration_band_correct_local.py#_axis_weights [src/archivia/restoration_band_correct_local.py:L22-L28]
- src/archivia/restoration_band_correct_local.py#preview_local_band_correction [src/archivia/restoration_band_correct_local.py:L68-L201] --calls (extracted)--> src/archivia/restoration_band_correct_local.py#_coefficient_nodes [src/archivia/restoration_band_correct_local.py:L7-L19]
- src/archivia/restoration_band_correct_local.py#preview_local_band_correction [src/archivia/restoration_band_correct_local.py:L68-L201] --calls (extracted)--> src/archivia/restoration_band_correct_local.py#_fixed_measurement [src/archivia/restoration_band_correct_local.py:L38-L65]
- src/archivia/restoration_band_correct_local.py#preview_local_band_correction [src/archivia/restoration_band_correct_local.py:L68-L201] --calls (extracted)--> src/archivia/restoration_band_correct_local.py#_wave [src/archivia/restoration_band_correct_local.py:L31-L35]
- src/archivia/restoration_band_correct_local.py#preview_local_band_correction [src/archivia/restoration_band_correct_local.py:L68-L201] --calls (inferred)--> src/archivia/restoration_band_local.py#diagnose_local_band_residual [src/archivia/restoration_band_local.py:L89-L158]

## Relações de entrada

- src/archivia/gui_restoration.py#RestorationDialog._preview_regional_residual.operation [src/archivia/gui_restoration.py:L1451-L1467] --calls (inferred)--> src/archivia/restoration_band_correct_local.py#preview_local_band_correction [src/archivia/restoration_band_correct_local.py:L68-L201]
- src/archivia/restoration_band_correct_local.py [src/archivia/restoration_band_correct_local.py:L1-L202] --contains (extracted)--> src/archivia/restoration_band_correct_local.py#_axis_weights [src/archivia/restoration_band_correct_local.py:L22-L28]
- src/archivia/restoration_band_correct_local.py [src/archivia/restoration_band_correct_local.py:L1-L202] --contains (extracted)--> src/archivia/restoration_band_correct_local.py#_coefficient_nodes [src/archivia/restoration_band_correct_local.py:L7-L19]
- src/archivia/restoration_band_correct_local.py [src/archivia/restoration_band_correct_local.py:L1-L202] --contains (extracted)--> src/archivia/restoration_band_correct_local.py#_fixed_measurement [src/archivia/restoration_band_correct_local.py:L38-L65]
- src/archivia/restoration_band_correct_local.py [src/archivia/restoration_band_correct_local.py:L1-L202] --contains (extracted)--> src/archivia/restoration_band_correct_local.py#_wave [src/archivia/restoration_band_correct_local.py:L31-L35]
- src/archivia/restoration_band_correct_local.py [src/archivia/restoration_band_correct_local.py:L1-L202] --contains (extracted)--> src/archivia/restoration_band_correct_local.py#preview_local_band_correction [src/archivia/restoration_band_correct_local.py:L68-L201]
- src/archivia/restoration_band_correct_local.py#preview_local_band_correction [src/archivia/restoration_band_correct_local.py:L68-L201] --calls (extracted)--> src/archivia/restoration_band_correct_local.py#_axis_weights [src/archivia/restoration_band_correct_local.py:L22-L28]
- src/archivia/restoration_band_correct_local.py#preview_local_band_correction [src/archivia/restoration_band_correct_local.py:L68-L201] --calls (extracted)--> src/archivia/restoration_band_correct_local.py#_coefficient_nodes [src/archivia/restoration_band_correct_local.py:L7-L19]
- src/archivia/restoration_band_correct_local.py#preview_local_band_correction [src/archivia/restoration_band_correct_local.py:L68-L201] --calls (extracted)--> src/archivia/restoration_band_correct_local.py#_fixed_measurement [src/archivia/restoration_band_correct_local.py:L38-L65]
- src/archivia/restoration_band_correct_local.py#preview_local_band_correction [src/archivia/restoration_band_correct_local.py:L68-L201] --calls (extracted)--> src/archivia/restoration_band_correct_local.py#_wave [src/archivia/restoration_band_correct_local.py:L31-L35]
- tests/test_restoration_band_correct_local.py#LocalCorrectionTests.preview [tests/test_restoration_band_correct_local.py:L25-L28] --calls (inferred)--> src/archivia/restoration_band_correct_local.py#preview_local_band_correction [src/archivia/restoration_band_correct_local.py:L68-L201]
- tests/test_restoration_band_correct_local.py#LocalCorrectionTests.test_shared_boundaries_and_inactive_cells [tests/test_restoration_band_correct_local.py:L50-L68] --calls (inferred)--> src/archivia/restoration_band_correct_local.py#_axis_weights [src/archivia/restoration_band_correct_local.py:L22-L28]
- tests/test_restoration_band_correct_local.py#LocalCorrectionTests.test_shared_boundaries_and_inactive_cells [tests/test_restoration_band_correct_local.py:L50-L68] --calls (inferred)--> src/archivia/restoration_band_correct_local.py#_coefficient_nodes [src/archivia/restoration_band_correct_local.py:L7-L19]
- tests/test_restoration_band_correct_local.py#LocalCorrectionTests.test_shared_boundaries_and_inactive_cells [tests/test_restoration_band_correct_local.py:L50-L68] --calls (inferred)--> src/archivia/restoration_band_correct_local.py#_wave [src/archivia/restoration_band_correct_local.py:L31-L35]
