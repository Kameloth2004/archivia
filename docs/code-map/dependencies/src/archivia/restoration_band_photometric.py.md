# src/archivia/restoration_band_photometric.py

## Símbolos

- src/archivia/restoration_band_photometric.py [src/archivia/restoration_band_photometric.py:L1-L216]
- src/archivia/restoration_band_photometric.py#_compare [src/archivia/restoration_band_photometric.py:L72-L152]
- src/archivia/restoration_band_photometric.py#_compare.improves [src/archivia/restoration_band_photometric.py:L133-L134]
- src/archivia/restoration_band_photometric.py#_compare.rms [src/archivia/restoration_band_photometric.py:L119-L120]
- src/archivia/restoration_band_photometric.py#_samples [src/archivia/restoration_band_photometric.py:L12-L69]
- src/archivia/restoration_band_photometric.py#diagnose_photometric_bands [src/archivia/restoration_band_photometric.py:L155-L215]

## Relações de saída

- src/archivia/restoration_band_photometric.py [src/archivia/restoration_band_photometric.py:L1-L216] --contains (extracted)--> src/archivia/restoration_band_photometric.py#_compare [src/archivia/restoration_band_photometric.py:L72-L152]
- src/archivia/restoration_band_photometric.py [src/archivia/restoration_band_photometric.py:L1-L216] --contains (extracted)--> src/archivia/restoration_band_photometric.py#_samples [src/archivia/restoration_band_photometric.py:L12-L69]
- src/archivia/restoration_band_photometric.py [src/archivia/restoration_band_photometric.py:L1-L216] --contains (extracted)--> src/archivia/restoration_band_photometric.py#diagnose_photometric_bands [src/archivia/restoration_band_photometric.py:L155-L215]
- src/archivia/restoration_band_photometric.py [src/archivia/restoration_band_photometric.py:L1-L216] --imports (extracted)--> .restoration_band_diagnostics [referência não resolvida]
- src/archivia/restoration_band_photometric.py [src/archivia/restoration_band_photometric.py:L1-L216] --imports (extracted)--> math [referência não resolvida]
- src/archivia/restoration_band_photometric.py#_compare [src/archivia/restoration_band_photometric.py:L72-L152] --calls (extracted)--> src/archivia/restoration_band_photometric.py#_compare.improves [src/archivia/restoration_band_photometric.py:L133-L134]
- src/archivia/restoration_band_photometric.py#_compare [src/archivia/restoration_band_photometric.py:L72-L152] --calls (extracted)--> src/archivia/restoration_band_photometric.py#_compare.rms [src/archivia/restoration_band_photometric.py:L119-L120]
- src/archivia/restoration_band_photometric.py#_compare [src/archivia/restoration_band_photometric.py:L72-L152] --contains (extracted)--> src/archivia/restoration_band_photometric.py#_compare.improves [src/archivia/restoration_band_photometric.py:L133-L134]
- src/archivia/restoration_band_photometric.py#_compare [src/archivia/restoration_band_photometric.py:L72-L152] --contains (extracted)--> src/archivia/restoration_band_photometric.py#_compare.rms [src/archivia/restoration_band_photometric.py:L119-L120]
- src/archivia/restoration_band_photometric.py#diagnose_photometric_bands [src/archivia/restoration_band_photometric.py:L155-L215] --calls (extracted)--> src/archivia/restoration_band_photometric.py#_compare [src/archivia/restoration_band_photometric.py:L72-L152]
- src/archivia/restoration_band_photometric.py#diagnose_photometric_bands [src/archivia/restoration_band_photometric.py:L155-L215] --calls (extracted)--> src/archivia/restoration_band_photometric.py#_samples [src/archivia/restoration_band_photometric.py:L12-L69]

## Relações de entrada

- scripts/diagnose_photometric_bands.py#main [scripts/diagnose_photometric_bands.py:L9-L56] --calls (inferred)--> src/archivia/restoration_band_photometric.py#diagnose_photometric_bands [src/archivia/restoration_band_photometric.py:L155-L215]
- src/archivia/restoration_band_photometric.py [src/archivia/restoration_band_photometric.py:L1-L216] --contains (extracted)--> src/archivia/restoration_band_photometric.py#_compare [src/archivia/restoration_band_photometric.py:L72-L152]
- src/archivia/restoration_band_photometric.py [src/archivia/restoration_band_photometric.py:L1-L216] --contains (extracted)--> src/archivia/restoration_band_photometric.py#_samples [src/archivia/restoration_band_photometric.py:L12-L69]
- src/archivia/restoration_band_photometric.py [src/archivia/restoration_band_photometric.py:L1-L216] --contains (extracted)--> src/archivia/restoration_band_photometric.py#diagnose_photometric_bands [src/archivia/restoration_band_photometric.py:L155-L215]
- src/archivia/restoration_band_photometric.py#_compare [src/archivia/restoration_band_photometric.py:L72-L152] --calls (extracted)--> src/archivia/restoration_band_photometric.py#_compare.improves [src/archivia/restoration_band_photometric.py:L133-L134]
- src/archivia/restoration_band_photometric.py#_compare [src/archivia/restoration_band_photometric.py:L72-L152] --calls (extracted)--> src/archivia/restoration_band_photometric.py#_compare.rms [src/archivia/restoration_band_photometric.py:L119-L120]
- src/archivia/restoration_band_photometric.py#_compare [src/archivia/restoration_band_photometric.py:L72-L152] --contains (extracted)--> src/archivia/restoration_band_photometric.py#_compare.improves [src/archivia/restoration_band_photometric.py:L133-L134]
- src/archivia/restoration_band_photometric.py#_compare [src/archivia/restoration_band_photometric.py:L72-L152] --contains (extracted)--> src/archivia/restoration_band_photometric.py#_compare.rms [src/archivia/restoration_band_photometric.py:L119-L120]
- src/archivia/restoration_band_photometric.py#diagnose_photometric_bands [src/archivia/restoration_band_photometric.py:L155-L215] --calls (extracted)--> src/archivia/restoration_band_photometric.py#_compare [src/archivia/restoration_band_photometric.py:L72-L152]
- src/archivia/restoration_band_photometric.py#diagnose_photometric_bands [src/archivia/restoration_band_photometric.py:L155-L215] --calls (extracted)--> src/archivia/restoration_band_photometric.py#_samples [src/archivia/restoration_band_photometric.py:L12-L69]
- src/archivia/restoration_band_photometric_multiscale.py#diagnose_photometric_multiscale [src/archivia/restoration_band_photometric_multiscale.py:L84-L143] --calls (inferred)--> src/archivia/restoration_band_photometric.py#_samples [src/archivia/restoration_band_photometric.py:L12-L69]
- src/archivia/restoration_band_photometric_multiscale.py#diagnose_photometric_multiscale [src/archivia/restoration_band_photometric_multiscale.py:L84-L143] --calls (inferred)--> src/archivia/restoration_band_photometric.py#diagnose_photometric_bands [src/archivia/restoration_band_photometric.py:L155-L215]
- tests/test_restoration_band_photometric.py#PhotometricTests.diagnose [tests/test_restoration_band_photometric.py:L21-L24] --calls (inferred)--> src/archivia/restoration_band_photometric.py#diagnose_photometric_bands [src/archivia/restoration_band_photometric.py:L155-L215]
- tests/test_restoration_band_photometric_multiscale.py#MultiscalePhotometricTests.test_multiscale_reference_and_read_only [tests/test_restoration_band_photometric_multiscale.py:L48-L67] --calls (inferred)--> src/archivia/restoration_band_photometric.py#diagnose_photometric_bands [src/archivia/restoration_band_photometric.py:L155-L215]
