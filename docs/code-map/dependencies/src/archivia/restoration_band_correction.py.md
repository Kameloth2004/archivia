# src/archivia/restoration_band_correction.py

## Símbolos

- src/archivia/restoration_band_correction.py [src/archivia/restoration_band_correction.py:L1-L131]
- src/archivia/restoration_band_correction.py#_interpolate_coefficients [src/archivia/restoration_band_correction.py:L9-L23]
- src/archivia/restoration_band_correction.py#correct_horizontal_bands [src/archivia/restoration_band_correction.py:L26-L130]

## Relações de saída

- src/archivia/restoration_band_correction.py [src/archivia/restoration_band_correction.py:L1-L131] --contains (extracted)--> src/archivia/restoration_band_correction.py#_interpolate_coefficients [src/archivia/restoration_band_correction.py:L9-L23]
- src/archivia/restoration_band_correction.py [src/archivia/restoration_band_correction.py:L1-L131] --contains (extracted)--> src/archivia/restoration_band_correction.py#correct_horizontal_bands [src/archivia/restoration_band_correction.py:L26-L130]
- src/archivia/restoration_band_correction.py [src/archivia/restoration_band_correction.py:L1-L131] --imports (extracted)--> .restoration_band_diagnostics [referência não resolvida]
- src/archivia/restoration_band_correction.py [src/archivia/restoration_band_correction.py:L1-L131] --imports (extracted)--> math [referência não resolvida]
- src/archivia/restoration_band_correction.py#correct_horizontal_bands [src/archivia/restoration_band_correction.py:L26-L130] --calls (extracted)--> src/archivia/restoration_band_correction.py#_interpolate_coefficients [src/archivia/restoration_band_correction.py:L9-L23]
- src/archivia/restoration_band_correction.py#correct_horizontal_bands [src/archivia/restoration_band_correction.py:L26-L130] --calls (inferred)--> src/archivia/restoration_band_diagnostics.py#_regional_profiles [src/archivia/restoration_band_diagnostics.py:L9-L40]
- src/archivia/restoration_band_correction.py#correct_horizontal_bands [src/archivia/restoration_band_correction.py:L26-L130] --calls (inferred)--> src/archivia/restoration_band_diagnostics.py#diagnose_horizontal_bands [src/archivia/restoration_band_diagnostics.py:L89-L192]

## Relações de entrada

- src/archivia/restoration_band_correction.py [src/archivia/restoration_band_correction.py:L1-L131] --contains (extracted)--> src/archivia/restoration_band_correction.py#_interpolate_coefficients [src/archivia/restoration_band_correction.py:L9-L23]
- src/archivia/restoration_band_correction.py [src/archivia/restoration_band_correction.py:L1-L131] --contains (extracted)--> src/archivia/restoration_band_correction.py#correct_horizontal_bands [src/archivia/restoration_band_correction.py:L26-L130]
- src/archivia/restoration_band_correction.py#correct_horizontal_bands [src/archivia/restoration_band_correction.py:L26-L130] --calls (extracted)--> src/archivia/restoration_band_correction.py#_interpolate_coefficients [src/archivia/restoration_band_correction.py:L9-L23]
