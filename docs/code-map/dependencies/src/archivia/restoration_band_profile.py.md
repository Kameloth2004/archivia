# src/archivia/restoration_band_profile.py

## Símbolos

- src/archivia/restoration_band_profile.py [src/archivia/restoration_band_profile.py:L1-L154]
- src/archivia/restoration_band_profile.py#_fold [src/archivia/restoration_band_profile.py:L9-L26]
- src/archivia/restoration_band_profile.py#_integrate [src/archivia/restoration_band_profile.py:L29-L39]
- src/archivia/restoration_band_profile.py#_measure [src/archivia/restoration_band_profile.py:L47-L91]
- src/archivia/restoration_band_profile.py#_measure.omitted [src/archivia/restoration_band_profile.py:L72-L75]
- src/archivia/restoration_band_profile.py#_rms [src/archivia/restoration_band_profile.py:L42-L44]
- src/archivia/restoration_band_profile.py#diagnose_periodic_profile [src/archivia/restoration_band_profile.py:L94-L153]

## Relações de saída

- src/archivia/restoration_band_profile.py [src/archivia/restoration_band_profile.py:L1-L154] --contains (extracted)--> src/archivia/restoration_band_profile.py#_fold [src/archivia/restoration_band_profile.py:L9-L26]
- src/archivia/restoration_band_profile.py [src/archivia/restoration_band_profile.py:L1-L154] --contains (extracted)--> src/archivia/restoration_band_profile.py#_integrate [src/archivia/restoration_band_profile.py:L29-L39]
- src/archivia/restoration_band_profile.py [src/archivia/restoration_band_profile.py:L1-L154] --contains (extracted)--> src/archivia/restoration_band_profile.py#_measure [src/archivia/restoration_band_profile.py:L47-L91]
- src/archivia/restoration_band_profile.py [src/archivia/restoration_band_profile.py:L1-L154] --contains (extracted)--> src/archivia/restoration_band_profile.py#_rms [src/archivia/restoration_band_profile.py:L42-L44]
- src/archivia/restoration_band_profile.py [src/archivia/restoration_band_profile.py:L1-L154] --contains (extracted)--> src/archivia/restoration_band_profile.py#diagnose_periodic_profile [src/archivia/restoration_band_profile.py:L94-L153]
- src/archivia/restoration_band_profile.py [src/archivia/restoration_band_profile.py:L1-L154] --imports (extracted)--> .restoration_band_diagnostics [referência não resolvida]
- src/archivia/restoration_band_profile.py [src/archivia/restoration_band_profile.py:L1-L154] --imports (extracted)--> .restoration_band_local [referência não resolvida]
- src/archivia/restoration_band_profile.py [src/archivia/restoration_band_profile.py:L1-L154] --imports (extracted)--> math [referência não resolvida]
- src/archivia/restoration_band_profile.py#_measure [src/archivia/restoration_band_profile.py:L47-L91] --calls (extracted)--> src/archivia/restoration_band_profile.py#_fold [src/archivia/restoration_band_profile.py:L9-L26]
- src/archivia/restoration_band_profile.py#_measure [src/archivia/restoration_band_profile.py:L47-L91] --calls (extracted)--> src/archivia/restoration_band_profile.py#_integrate [src/archivia/restoration_band_profile.py:L29-L39]
- src/archivia/restoration_band_profile.py#_measure [src/archivia/restoration_band_profile.py:L47-L91] --calls (extracted)--> src/archivia/restoration_band_profile.py#_measure.omitted [src/archivia/restoration_band_profile.py:L72-L75]
- src/archivia/restoration_band_profile.py#_measure [src/archivia/restoration_band_profile.py:L47-L91] --calls (extracted)--> src/archivia/restoration_band_profile.py#_rms [src/archivia/restoration_band_profile.py:L42-L44]
- src/archivia/restoration_band_profile.py#_measure [src/archivia/restoration_band_profile.py:L47-L91] --contains (extracted)--> src/archivia/restoration_band_profile.py#_measure.omitted [src/archivia/restoration_band_profile.py:L72-L75]
- src/archivia/restoration_band_profile.py#diagnose_periodic_profile [src/archivia/restoration_band_profile.py:L94-L153] --calls (extracted)--> src/archivia/restoration_band_profile.py#_measure [src/archivia/restoration_band_profile.py:L47-L91]
- src/archivia/restoration_band_profile.py#diagnose_periodic_profile [src/archivia/restoration_band_profile.py:L94-L153] --calls (inferred)--> src/archivia/restoration_band_local.py#_profiles [src/archivia/restoration_band_local.py:L9-L42]

## Relações de entrada

- src/archivia/gui_restoration.py#RestorationDialog._analyze_regional_profile [src/archivia/gui_restoration.py:L1574-L1599] --calls (inferred)--> src/archivia/restoration_band_profile.py#diagnose_periodic_profile [src/archivia/restoration_band_profile.py:L94-L153]
- src/archivia/restoration_band_correct_profile.py#preview_periodic_profile_correction [src/archivia/restoration_band_correct_profile.py:L8-L158] --calls (inferred)--> src/archivia/restoration_band_profile.py#diagnose_periodic_profile [src/archivia/restoration_band_profile.py:L94-L153]
- src/archivia/restoration_band_profile.py [src/archivia/restoration_band_profile.py:L1-L154] --contains (extracted)--> src/archivia/restoration_band_profile.py#_fold [src/archivia/restoration_band_profile.py:L9-L26]
- src/archivia/restoration_band_profile.py [src/archivia/restoration_band_profile.py:L1-L154] --contains (extracted)--> src/archivia/restoration_band_profile.py#_integrate [src/archivia/restoration_band_profile.py:L29-L39]
- src/archivia/restoration_band_profile.py [src/archivia/restoration_band_profile.py:L1-L154] --contains (extracted)--> src/archivia/restoration_band_profile.py#_measure [src/archivia/restoration_band_profile.py:L47-L91]
- src/archivia/restoration_band_profile.py [src/archivia/restoration_band_profile.py:L1-L154] --contains (extracted)--> src/archivia/restoration_band_profile.py#_rms [src/archivia/restoration_band_profile.py:L42-L44]
- src/archivia/restoration_band_profile.py [src/archivia/restoration_band_profile.py:L1-L154] --contains (extracted)--> src/archivia/restoration_band_profile.py#diagnose_periodic_profile [src/archivia/restoration_band_profile.py:L94-L153]
- src/archivia/restoration_band_profile.py#_measure [src/archivia/restoration_band_profile.py:L47-L91] --calls (extracted)--> src/archivia/restoration_band_profile.py#_fold [src/archivia/restoration_band_profile.py:L9-L26]
- src/archivia/restoration_band_profile.py#_measure [src/archivia/restoration_band_profile.py:L47-L91] --calls (extracted)--> src/archivia/restoration_band_profile.py#_integrate [src/archivia/restoration_band_profile.py:L29-L39]
- src/archivia/restoration_band_profile.py#_measure [src/archivia/restoration_band_profile.py:L47-L91] --calls (extracted)--> src/archivia/restoration_band_profile.py#_measure.omitted [src/archivia/restoration_band_profile.py:L72-L75]
- src/archivia/restoration_band_profile.py#_measure [src/archivia/restoration_band_profile.py:L47-L91] --calls (extracted)--> src/archivia/restoration_band_profile.py#_rms [src/archivia/restoration_band_profile.py:L42-L44]
- src/archivia/restoration_band_profile.py#_measure [src/archivia/restoration_band_profile.py:L47-L91] --contains (extracted)--> src/archivia/restoration_band_profile.py#_measure.omitted [src/archivia/restoration_band_profile.py:L72-L75]
- src/archivia/restoration_band_profile.py#diagnose_periodic_profile [src/archivia/restoration_band_profile.py:L94-L153] --calls (extracted)--> src/archivia/restoration_band_profile.py#_measure [src/archivia/restoration_band_profile.py:L47-L91]
- tests/test_restoration_band_correct_profile.py#ProfileCorrectionTests.test_fundamental_alone_does_not_authorize_remainder [tests/test_restoration_band_correct_profile.py:L77-L84] --calls (inferred)--> src/archivia/restoration_band_profile.py#diagnose_periodic_profile [src/archivia/restoration_band_profile.py:L94-L153]
- tests/test_restoration_band_profile.py#PeriodicProfileTests.diagnose [tests/test_restoration_band_profile.py:L22-L25] --calls (inferred)--> src/archivia/restoration_band_profile.py#diagnose_periodic_profile [src/archivia/restoration_band_profile.py:L94-L153]
