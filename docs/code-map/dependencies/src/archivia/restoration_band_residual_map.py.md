# src/archivia/restoration_band_residual_map.py

## Símbolos

- src/archivia/restoration_band_residual_map.py [src/archivia/restoration_band_residual_map.py:L1-L61]
- src/archivia/restoration_band_residual_map.py#compare_periodic_residuals [src/archivia/restoration_band_residual_map.py:L6-L60]

## Relações de saída

- src/archivia/restoration_band_residual_map.py [src/archivia/restoration_band_residual_map.py:L1-L61] --contains (extracted)--> src/archivia/restoration_band_residual_map.py#compare_periodic_residuals [src/archivia/restoration_band_residual_map.py:L6-L60]
- src/archivia/restoration_band_residual_map.py [src/archivia/restoration_band_residual_map.py:L1-L61] --imports (extracted)--> .restoration_band_profile [referência não resolvida]
- src/archivia/restoration_band_residual_map.py#compare_periodic_residuals [src/archivia/restoration_band_residual_map.py:L6-L60] --calls (inferred)--> src/archivia/restoration_band_profile.py#diagnose_periodic_profile [src/archivia/restoration_band_profile.py:L142-L201]

## Relações de entrada

- scripts/diagnose_residual_map.py#main [scripts/diagnose_residual_map.py:L11-L42] --calls (inferred)--> src/archivia/restoration_band_residual_map.py#compare_periodic_residuals [src/archivia/restoration_band_residual_map.py:L6-L60]
- src/archivia/restoration_band_residual_map.py [src/archivia/restoration_band_residual_map.py:L1-L61] --contains (extracted)--> src/archivia/restoration_band_residual_map.py#compare_periodic_residuals [src/archivia/restoration_band_residual_map.py:L6-L60]
- tests/test_restoration_band_residual_map.py#ResidualMapTests.test_local_residual_and_read_only [tests/test_restoration_band_residual_map.py:L13-L33] --calls (inferred)--> src/archivia/restoration_band_residual_map.py#compare_periodic_residuals [src/archivia/restoration_band_residual_map.py:L6-L60]
- tests/test_restoration_band_residual_map.py#ResidualMapTests.test_mask_and_validation [tests/test_restoration_band_residual_map.py:L35-L44] --calls (inferred)--> src/archivia/restoration_band_residual_map.py#compare_periodic_residuals [src/archivia/restoration_band_residual_map.py:L6-L60]
