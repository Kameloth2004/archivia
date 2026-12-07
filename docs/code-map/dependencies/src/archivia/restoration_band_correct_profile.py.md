# src/archivia/restoration_band_correct_profile.py

## Símbolos

- src/archivia/restoration_band_correct_profile.py [src/archivia/restoration_band_correct_profile.py:L1-L159]
- src/archivia/restoration_band_correct_profile.py#preview_periodic_profile_correction [src/archivia/restoration_band_correct_profile.py:L8-L158]

## Relações de saída

- src/archivia/restoration_band_correct_profile.py [src/archivia/restoration_band_correct_profile.py:L1-L159] --contains (extracted)--> src/archivia/restoration_band_correct_profile.py#preview_periodic_profile_correction [src/archivia/restoration_band_correct_profile.py:L8-L158]
- src/archivia/restoration_band_correct_profile.py [src/archivia/restoration_band_correct_profile.py:L1-L159] --imports (extracted)--> .restoration_band_correct_local [referência não resolvida]
- src/archivia/restoration_band_correct_profile.py [src/archivia/restoration_band_correct_profile.py:L1-L159] --imports (extracted)--> .restoration_band_profile [referência não resolvida]
- src/archivia/restoration_band_correct_profile.py#preview_periodic_profile_correction [src/archivia/restoration_band_correct_profile.py:L8-L158] --calls (inferred)--> src/archivia/restoration_band_correct_local.py#_axis_weights [src/archivia/restoration_band_correct_local.py:L22-L28]
- src/archivia/restoration_band_correct_profile.py#preview_periodic_profile_correction [src/archivia/restoration_band_correct_profile.py:L8-L158] --calls (inferred)--> src/archivia/restoration_band_correct_local.py#_coefficient_nodes [src/archivia/restoration_band_correct_local.py:L7-L19]
- src/archivia/restoration_band_correct_profile.py#preview_periodic_profile_correction [src/archivia/restoration_band_correct_profile.py:L8-L158] --calls (inferred)--> src/archivia/restoration_band_correct_local.py#_wave [src/archivia/restoration_band_correct_local.py:L31-L35]
- src/archivia/restoration_band_correct_profile.py#preview_periodic_profile_correction [src/archivia/restoration_band_correct_profile.py:L8-L158] --calls (inferred)--> src/archivia/restoration_band_profile.py#diagnose_periodic_profile [src/archivia/restoration_band_profile.py:L94-L153]

## Relações de entrada

- src/archivia/gui_restoration.py#RestorationDialog._preview_regional_profile.operation [src/archivia/gui_restoration.py:L1639-L1663] --calls (inferred)--> src/archivia/restoration_band_correct_profile.py#preview_periodic_profile_correction [src/archivia/restoration_band_correct_profile.py:L8-L158]
- src/archivia/restoration_band_correct_profile.py [src/archivia/restoration_band_correct_profile.py:L1-L159] --contains (extracted)--> src/archivia/restoration_band_correct_profile.py#preview_periodic_profile_correction [src/archivia/restoration_band_correct_profile.py:L8-L158]
- tests/test_restoration_band_correct_profile.py#ProfileCorrectionTests.preview [tests/test_restoration_band_correct_profile.py:L23-L26] --calls (inferred)--> src/archivia/restoration_band_correct_profile.py#preview_periodic_profile_correction [src/archivia/restoration_band_correct_profile.py:L8-L158]
