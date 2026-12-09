# src/archivia/restoration_band_residual.py

## Símbolos

- src/archivia/restoration_band_residual.py [src/archivia/restoration_band_residual.py:L1-L65]
- src/archivia/restoration_band_residual.py#measure_band_residual [src/archivia/restoration_band_residual.py:L9-L64]

## Relações de saída

- src/archivia/restoration_band_residual.py [src/archivia/restoration_band_residual.py:L1-L65] --contains (extracted)--> src/archivia/restoration_band_residual.py#measure_band_residual [src/archivia/restoration_band_residual.py:L9-L64]
- src/archivia/restoration_band_residual.py [src/archivia/restoration_band_residual.py:L1-L65] --imports (extracted)--> .restoration_band_diagnostics [referência não resolvida]
- src/archivia/restoration_band_residual.py [src/archivia/restoration_band_residual.py:L1-L65] --imports (extracted)--> math [referência não resolvida]
- src/archivia/restoration_band_residual.py#measure_band_residual [src/archivia/restoration_band_residual.py:L9-L64] --calls (inferred)--> src/archivia/restoration_band_diagnostics.py#_regional_profiles [src/archivia/restoration_band_diagnostics.py:L9-L49]
- src/archivia/restoration_band_residual.py#measure_band_residual [src/archivia/restoration_band_residual.py:L9-L64] --calls (inferred)--> src/archivia/restoration_band_diagnostics.py#diagnose_horizontal_bands [src/archivia/restoration_band_diagnostics.py:L104-L207]

## Relações de entrada

- src/archivia/restoration_band_correction.py#preview_horizontal_bands [src/archivia/restoration_band_correction.py:L133-L144] --calls (inferred)--> src/archivia/restoration_band_residual.py#measure_band_residual [src/archivia/restoration_band_residual.py:L9-L64]
- src/archivia/restoration_band_hybrid.py#preview_band_hybrid [src/archivia/restoration_band_hybrid.py:L9-L90] --calls (inferred)--> src/archivia/restoration_band_residual.py#measure_band_residual [src/archivia/restoration_band_residual.py:L9-L64]
- src/archivia/restoration_band_residual.py [src/archivia/restoration_band_residual.py:L1-L65] --contains (extracted)--> src/archivia/restoration_band_residual.py#measure_band_residual [src/archivia/restoration_band_residual.py:L9-L64]
- tests/test_restoration_band_hybrid.py#BandHybridTests.test_reduction_measured_against_source [tests/test_restoration_band_hybrid.py:L64-L71] --calls (inferred)--> src/archivia/restoration_band_residual.py#measure_band_residual [src/archivia/restoration_band_residual.py:L9-L64]
- tests/test_restoration_band_residual.py#BandResidualTests.measure [tests/test_restoration_band_residual.py:L25-L26] --calls (inferred)--> src/archivia/restoration_band_residual.py#measure_band_residual [src/archivia/restoration_band_residual.py:L9-L64]
- tests/test_restoration_band_residual.py#BandResidualTests.test_reject_incompatible_input_and_unsupported_period [tests/test_restoration_band_residual.py:L108-L119] --calls (inferred)--> src/archivia/restoration_band_residual.py#measure_band_residual [src/archivia/restoration_band_residual.py:L9-L64]
