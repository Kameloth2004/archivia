# src/archivia/restoration_band_diagnostics.py

## Símbolos

- src/archivia/restoration_band_diagnostics.py [src/archivia/restoration_band_diagnostics.py:L1-L202]
- src/archivia/restoration_band_diagnostics.py#_estimate_band_width [src/archivia/restoration_band_diagnostics.py:L52-L95]
- src/archivia/restoration_band_diagnostics.py#_regional_profiles [src/archivia/restoration_band_diagnostics.py:L9-L49]
- src/archivia/restoration_band_diagnostics.py#diagnose_horizontal_bands [src/archivia/restoration_band_diagnostics.py:L98-L201]

## Relações de saída

- src/archivia/restoration_band_diagnostics.py [src/archivia/restoration_band_diagnostics.py:L1-L202] --contains (extracted)--> src/archivia/restoration_band_diagnostics.py#_estimate_band_width [src/archivia/restoration_band_diagnostics.py:L52-L95]
- src/archivia/restoration_band_diagnostics.py [src/archivia/restoration_band_diagnostics.py:L1-L202] --contains (extracted)--> src/archivia/restoration_band_diagnostics.py#_regional_profiles [src/archivia/restoration_band_diagnostics.py:L9-L49]
- src/archivia/restoration_band_diagnostics.py [src/archivia/restoration_band_diagnostics.py:L1-L202] --contains (extracted)--> src/archivia/restoration_band_diagnostics.py#diagnose_horizontal_bands [src/archivia/restoration_band_diagnostics.py:L98-L201]
- src/archivia/restoration_band_diagnostics.py [src/archivia/restoration_band_diagnostics.py:L1-L202] --imports (extracted)--> math [referência não resolvida]
- src/archivia/restoration_band_diagnostics.py#diagnose_horizontal_bands [src/archivia/restoration_band_diagnostics.py:L98-L201] --calls (extracted)--> src/archivia/restoration_band_diagnostics.py#_estimate_band_width [src/archivia/restoration_band_diagnostics.py:L52-L95]
- src/archivia/restoration_band_diagnostics.py#diagnose_horizontal_bands [src/archivia/restoration_band_diagnostics.py:L98-L201] --calls (extracted)--> src/archivia/restoration_band_diagnostics.py#_regional_profiles [src/archivia/restoration_band_diagnostics.py:L9-L49]

## Relações de entrada

- src/archivia/gui_restoration.py#RestorationDialog._detect_regional [src/archivia/gui_restoration.py:L1223-L1235] --calls (inferred)--> src/archivia/restoration_band_diagnostics.py#diagnose_horizontal_bands [src/archivia/restoration_band_diagnostics.py:L98-L201]
- src/archivia/restoration_band_correction.py#correct_horizontal_bands [src/archivia/restoration_band_correction.py:L26-L130] --calls (inferred)--> src/archivia/restoration_band_diagnostics.py#_regional_profiles [src/archivia/restoration_band_diagnostics.py:L9-L49]
- src/archivia/restoration_band_correction.py#correct_horizontal_bands [src/archivia/restoration_band_correction.py:L26-L130] --calls (inferred)--> src/archivia/restoration_band_diagnostics.py#diagnose_horizontal_bands [src/archivia/restoration_band_diagnostics.py:L98-L201]
- src/archivia/restoration_band_diagnostics.py [src/archivia/restoration_band_diagnostics.py:L1-L202] --contains (extracted)--> src/archivia/restoration_band_diagnostics.py#_estimate_band_width [src/archivia/restoration_band_diagnostics.py:L52-L95]
- src/archivia/restoration_band_diagnostics.py [src/archivia/restoration_band_diagnostics.py:L1-L202] --contains (extracted)--> src/archivia/restoration_band_diagnostics.py#_regional_profiles [src/archivia/restoration_band_diagnostics.py:L9-L49]
- src/archivia/restoration_band_diagnostics.py [src/archivia/restoration_band_diagnostics.py:L1-L202] --contains (extracted)--> src/archivia/restoration_band_diagnostics.py#diagnose_horizontal_bands [src/archivia/restoration_band_diagnostics.py:L98-L201]
- src/archivia/restoration_band_diagnostics.py#diagnose_horizontal_bands [src/archivia/restoration_band_diagnostics.py:L98-L201] --calls (extracted)--> src/archivia/restoration_band_diagnostics.py#_estimate_band_width [src/archivia/restoration_band_diagnostics.py:L52-L95]
- src/archivia/restoration_band_diagnostics.py#diagnose_horizontal_bands [src/archivia/restoration_band_diagnostics.py:L98-L201] --calls (extracted)--> src/archivia/restoration_band_diagnostics.py#_regional_profiles [src/archivia/restoration_band_diagnostics.py:L9-L49]
- src/archivia/restoration_band_residual.py#measure_band_residual [src/archivia/restoration_band_residual.py:L9-L64] --calls (inferred)--> src/archivia/restoration_band_diagnostics.py#_regional_profiles [src/archivia/restoration_band_diagnostics.py:L9-L49]
- src/archivia/restoration_band_residual.py#measure_band_residual [src/archivia/restoration_band_residual.py:L9-L64] --calls (inferred)--> src/archivia/restoration_band_diagnostics.py#diagnose_horizontal_bands [src/archivia/restoration_band_diagnostics.py:L98-L201]
- tests/test_restoration_band_correction.py#BandCorrectionTests.correction [tests/test_restoration_band_correction.py:L26-L31] --calls (inferred)--> src/archivia/restoration_band_diagnostics.py#diagnose_horizontal_bands [src/archivia/restoration_band_diagnostics.py:L98-L201]
- tests/test_restoration_band_diagnostics.py#BandDiagnosticTests.test_constant_gradient_single_edge_and_vertical_detail [tests/test_restoration_band_diagnostics.py:L69-L75] --calls (inferred)--> src/archivia/restoration_band_diagnostics.py#diagnose_horizontal_bands [src/archivia/restoration_band_diagnostics.py:L98-L201]
- tests/test_restoration_band_diagnostics.py#BandDiagnosticTests.test_fractional_period_and_variable_amplitude [tests/test_restoration_band_diagnostics.py:L25-L34] --calls (inferred)--> src/archivia/restoration_band_diagnostics.py#diagnose_horizontal_bands [src/archivia/restoration_band_diagnostics.py:L98-L201]
- tests/test_restoration_band_diagnostics.py#BandDiagnosticTests.test_local_pattern_and_inconsistent_phase [tests/test_restoration_band_diagnostics.py:L77-L83] --calls (inferred)--> src/archivia/restoration_band_diagnostics.py#diagnose_horizontal_bands [src/archivia/restoration_band_diagnostics.py:L98-L201]
- tests/test_restoration_band_diagnostics.py#BandDiagnosticTests.test_narrow_bands_group_harmonics [tests/test_restoration_band_diagnostics.py:L36-L42] --calls (inferred)--> src/archivia/restoration_band_diagnostics.py#diagnose_horizontal_bands [src/archivia/restoration_band_diagnostics.py:L98-L201]
- tests/test_restoration_band_diagnostics.py#BandDiagnosticTests.test_no_evidence_and_insufficient_context [tests/test_restoration_band_diagnostics.py:L116-L122] --calls (inferred)--> src/archivia/restoration_band_diagnostics.py#diagnose_horizontal_bands [src/archivia/restoration_band_diagnostics.py:L98-L201]
- tests/test_restoration_band_diagnostics.py#BandDiagnosticTests.test_rgb_rgba_and_excluded_regions [tests/test_restoration_band_diagnostics.py:L85-L106] --calls (inferred)--> src/archivia/restoration_band_diagnostics.py#diagnose_horizontal_bands [src/archivia/restoration_band_diagnostics.py:L98-L201]
- tests/test_restoration_band_diagnostics.py#BandDiagnosticTests.test_sparse_exclusion [tests/test_restoration_band_diagnostics.py:L108-L114] --calls (inferred)--> src/archivia/restoration_band_diagnostics.py#diagnose_horizontal_bands [src/archivia/restoration_band_diagnostics.py:L98-L201]
- tests/test_restoration_band_diagnostics.py#BandDiagnosticTests.test_two_independent_periods [tests/test_restoration_band_diagnostics.py:L62-L67] --calls (inferred)--> src/archivia/restoration_band_diagnostics.py#diagnose_horizontal_bands [src/archivia/restoration_band_diagnostics.py:L98-L201]
- tests/test_restoration_band_diagnostics.py#BandDiagnosticTests.test_validation [tests/test_restoration_band_diagnostics.py:L124-L134] --calls (inferred)--> src/archivia/restoration_band_diagnostics.py#diagnose_horizontal_bands [src/archivia/restoration_band_diagnostics.py:L98-L201]
- tests/test_restoration_band_diagnostics.py#BandDiagnosticTests.test_width_and_polarity_of_narrow_bands [tests/test_restoration_band_diagnostics.py:L44-L52] --calls (inferred)--> src/archivia/restoration_band_diagnostics.py#diagnose_horizontal_bands [src/archivia/restoration_band_diagnostics.py:L98-L201]
- tests/test_restoration_band_diagnostics.py#BandDiagnosticTests.test_width_not_inferred_for_sinusoid_or_symmetric_bands [tests/test_restoration_band_diagnostics.py:L54-L60] --calls (inferred)--> src/archivia/restoration_band_diagnostics.py#diagnose_horizontal_bands [src/archivia/restoration_band_diagnostics.py:L98-L201]
- tests/test_restoration_band_residual.py#BandResidualTests.test_nearly_removed_pattern_still_measurable [tests/test_restoration_band_residual.py:L60-L65] --calls (inferred)--> src/archivia/restoration_band_diagnostics.py#diagnose_horizontal_bands [src/archivia/restoration_band_diagnostics.py:L98-L201]
