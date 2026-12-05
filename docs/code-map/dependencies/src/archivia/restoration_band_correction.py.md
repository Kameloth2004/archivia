# src/archivia/restoration_band_correction.py

## Símbolos

- src/archivia/restoration_band_correction.py [src/archivia/restoration_band_correction.py:L1-L145]
- src/archivia/restoration_band_correction.py#_interpolate_coefficients [src/archivia/restoration_band_correction.py:L9-L23]
- src/archivia/restoration_band_correction.py#correct_horizontal_bands [src/archivia/restoration_band_correction.py:L26-L130]
- src/archivia/restoration_band_correction.py#preview_horizontal_bands [src/archivia/restoration_band_correction.py:L133-L144]

## Relações de saída

- src/archivia/restoration_band_correction.py [src/archivia/restoration_band_correction.py:L1-L145] --contains (extracted)--> src/archivia/restoration_band_correction.py#_interpolate_coefficients [src/archivia/restoration_band_correction.py:L9-L23]
- src/archivia/restoration_band_correction.py [src/archivia/restoration_band_correction.py:L1-L145] --contains (extracted)--> src/archivia/restoration_band_correction.py#correct_horizontal_bands [src/archivia/restoration_band_correction.py:L26-L130]
- src/archivia/restoration_band_correction.py [src/archivia/restoration_band_correction.py:L1-L145] --contains (extracted)--> src/archivia/restoration_band_correction.py#preview_horizontal_bands [src/archivia/restoration_band_correction.py:L133-L144]
- src/archivia/restoration_band_correction.py [src/archivia/restoration_band_correction.py:L1-L145] --imports (extracted)--> .restoration_band_diagnostics [referência não resolvida]
- src/archivia/restoration_band_correction.py [src/archivia/restoration_band_correction.py:L1-L145] --imports (extracted)--> .restoration_band_residual [referência não resolvida]
- src/archivia/restoration_band_correction.py [src/archivia/restoration_band_correction.py:L1-L145] --imports (extracted)--> math [referência não resolvida]
- src/archivia/restoration_band_correction.py#correct_horizontal_bands [src/archivia/restoration_band_correction.py:L26-L130] --calls (extracted)--> src/archivia/restoration_band_correction.py#_interpolate_coefficients [src/archivia/restoration_band_correction.py:L9-L23]
- src/archivia/restoration_band_correction.py#correct_horizontal_bands [src/archivia/restoration_band_correction.py:L26-L130] --calls (inferred)--> src/archivia/restoration_band_diagnostics.py#_regional_profiles [src/archivia/restoration_band_diagnostics.py:L9-L49]
- src/archivia/restoration_band_correction.py#correct_horizontal_bands [src/archivia/restoration_band_correction.py:L26-L130] --calls (inferred)--> src/archivia/restoration_band_diagnostics.py#diagnose_horizontal_bands [src/archivia/restoration_band_diagnostics.py:L104-L207]
- src/archivia/restoration_band_correction.py#preview_horizontal_bands [src/archivia/restoration_band_correction.py:L133-L144] --calls (extracted)--> src/archivia/restoration_band_correction.py#correct_horizontal_bands [src/archivia/restoration_band_correction.py:L26-L130]
- src/archivia/restoration_band_correction.py#preview_horizontal_bands [src/archivia/restoration_band_correction.py:L133-L144] --calls (inferred)--> src/archivia/restoration_band_residual.py#measure_band_residual [src/archivia/restoration_band_residual.py:L9-L64]

## Relações de entrada

- src/archivia/restoration_band_correction.py [src/archivia/restoration_band_correction.py:L1-L145] --contains (extracted)--> src/archivia/restoration_band_correction.py#_interpolate_coefficients [src/archivia/restoration_band_correction.py:L9-L23]
- src/archivia/restoration_band_correction.py [src/archivia/restoration_band_correction.py:L1-L145] --contains (extracted)--> src/archivia/restoration_band_correction.py#correct_horizontal_bands [src/archivia/restoration_band_correction.py:L26-L130]
- src/archivia/restoration_band_correction.py [src/archivia/restoration_band_correction.py:L1-L145] --contains (extracted)--> src/archivia/restoration_band_correction.py#preview_horizontal_bands [src/archivia/restoration_band_correction.py:L133-L144]
- src/archivia/restoration_band_correction.py#correct_horizontal_bands [src/archivia/restoration_band_correction.py:L26-L130] --calls (extracted)--> src/archivia/restoration_band_correction.py#_interpolate_coefficients [src/archivia/restoration_band_correction.py:L9-L23]
- src/archivia/restoration_band_correction.py#preview_horizontal_bands [src/archivia/restoration_band_correction.py:L133-L144] --calls (extracted)--> src/archivia/restoration_band_correction.py#correct_horizontal_bands [src/archivia/restoration_band_correction.py:L26-L130]
- src/archivia/restoration_band_hybrid.py#preview_band_hybrid [src/archivia/restoration_band_hybrid.py:L9-L90] --calls (inferred)--> src/archivia/restoration_band_correction.py#correct_horizontal_bands [src/archivia/restoration_band_correction.py:L26-L130]
- tests/test_restoration_band_correction.py#BandCorrectionTests.correction [tests/test_restoration_band_correction.py:L26-L31] --calls (inferred)--> src/archivia/restoration_band_correction.py#correct_horizontal_bands [src/archivia/restoration_band_correction.py:L26-L130]
- tests/test_restoration_band_correction.py#BandCorrectionTests.test_invalid_parameters [tests/test_restoration_band_correction.py:L105-L114] --calls (inferred)--> src/archivia/restoration_band_correction.py#correct_horizontal_bands [src/archivia/restoration_band_correction.py:L26-L130]
- tests/test_restoration_band_correction.py#BandCorrectionTests.test_reject_unsupported_period [tests/test_restoration_band_correction.py:L98-L103] --calls (inferred)--> src/archivia/restoration_band_correction.py#correct_horizontal_bands [src/archivia/restoration_band_correction.py:L26-L130]
- tests/test_restoration_band_hybrid.py#BandHybridTests.test_independent_estimates_and_single_blend [tests/test_restoration_band_hybrid.py:L45-L55] --calls (inferred)--> src/archivia/restoration_band_correction.py#correct_horizontal_bands [src/archivia/restoration_band_correction.py:L26-L130]
- tests/test_restoration_band_hybrid.py#BandHybridTests.test_spectral_endpoint_is_masked [tests/test_restoration_band_hybrid.py:L37-L43] --calls (inferred)--> src/archivia/restoration_band_correction.py#correct_horizontal_bands [src/archivia/restoration_band_correction.py:L26-L130]
- tests/test_restoration_band_residual.py#BandResidualTests.test_harmonics_are_included_even_after_correction [tests/test_restoration_band_residual.py:L83-L89] --calls (inferred)--> src/archivia/restoration_band_correction.py#correct_horizontal_bands [src/archivia/restoration_band_correction.py:L26-L130]
