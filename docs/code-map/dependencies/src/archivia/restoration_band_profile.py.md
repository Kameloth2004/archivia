# src/archivia/restoration_band_profile.py

## Símbolos

- src/archivia/restoration_band_profile.py [src/archivia/restoration_band_profile.py:L1-L137]
- src/archivia/restoration_band_profile.py#_fold [src/archivia/restoration_band_profile.py:L9-L26]
- src/archivia/restoration_band_profile.py#_integrate [src/archivia/restoration_band_profile.py:L29-L39]
- src/archivia/restoration_band_profile.py#_measure [src/archivia/restoration_band_profile.py:L47-L74]
- src/archivia/restoration_band_profile.py#_rms [src/archivia/restoration_band_profile.py:L42-L44]
- src/archivia/restoration_band_profile.py#diagnose_periodic_profile [src/archivia/restoration_band_profile.py:L77-L136]

## Relações de saída

- src/archivia/restoration_band_profile.py [src/archivia/restoration_band_profile.py:L1-L137] --contains (extracted)--> src/archivia/restoration_band_profile.py#_fold [src/archivia/restoration_band_profile.py:L9-L26]
- src/archivia/restoration_band_profile.py [src/archivia/restoration_band_profile.py:L1-L137] --contains (extracted)--> src/archivia/restoration_band_profile.py#_integrate [src/archivia/restoration_band_profile.py:L29-L39]
- src/archivia/restoration_band_profile.py [src/archivia/restoration_band_profile.py:L1-L137] --contains (extracted)--> src/archivia/restoration_band_profile.py#_measure [src/archivia/restoration_band_profile.py:L47-L74]
- src/archivia/restoration_band_profile.py [src/archivia/restoration_band_profile.py:L1-L137] --contains (extracted)--> src/archivia/restoration_band_profile.py#_rms [src/archivia/restoration_band_profile.py:L42-L44]
- src/archivia/restoration_band_profile.py [src/archivia/restoration_band_profile.py:L1-L137] --contains (extracted)--> src/archivia/restoration_band_profile.py#diagnose_periodic_profile [src/archivia/restoration_band_profile.py:L77-L136]
- src/archivia/restoration_band_profile.py [src/archivia/restoration_band_profile.py:L1-L137] --imports (extracted)--> .restoration_band_diagnostics [referência não resolvida]
- src/archivia/restoration_band_profile.py [src/archivia/restoration_band_profile.py:L1-L137] --imports (extracted)--> .restoration_band_local [referência não resolvida]
- src/archivia/restoration_band_profile.py [src/archivia/restoration_band_profile.py:L1-L137] --imports (extracted)--> math [referência não resolvida]
- src/archivia/restoration_band_profile.py#_measure [src/archivia/restoration_band_profile.py:L47-L74] --calls (extracted)--> src/archivia/restoration_band_profile.py#_fold [src/archivia/restoration_band_profile.py:L9-L26]
- src/archivia/restoration_band_profile.py#_measure [src/archivia/restoration_band_profile.py:L47-L74] --calls (extracted)--> src/archivia/restoration_band_profile.py#_integrate [src/archivia/restoration_band_profile.py:L29-L39]
- src/archivia/restoration_band_profile.py#_measure [src/archivia/restoration_band_profile.py:L47-L74] --calls (extracted)--> src/archivia/restoration_band_profile.py#_rms [src/archivia/restoration_band_profile.py:L42-L44]
- src/archivia/restoration_band_profile.py#diagnose_periodic_profile [src/archivia/restoration_band_profile.py:L77-L136] --calls (extracted)--> src/archivia/restoration_band_profile.py#_measure [src/archivia/restoration_band_profile.py:L47-L74]
- src/archivia/restoration_band_profile.py#diagnose_periodic_profile [src/archivia/restoration_band_profile.py:L77-L136] --calls (inferred)--> src/archivia/restoration_band_local.py#_profiles [src/archivia/restoration_band_local.py:L9-L42]

## Relações de entrada

- src/archivia/restoration_band_profile.py [src/archivia/restoration_band_profile.py:L1-L137] --contains (extracted)--> src/archivia/restoration_band_profile.py#_fold [src/archivia/restoration_band_profile.py:L9-L26]
- src/archivia/restoration_band_profile.py [src/archivia/restoration_band_profile.py:L1-L137] --contains (extracted)--> src/archivia/restoration_band_profile.py#_integrate [src/archivia/restoration_band_profile.py:L29-L39]
- src/archivia/restoration_band_profile.py [src/archivia/restoration_band_profile.py:L1-L137] --contains (extracted)--> src/archivia/restoration_band_profile.py#_measure [src/archivia/restoration_band_profile.py:L47-L74]
- src/archivia/restoration_band_profile.py [src/archivia/restoration_band_profile.py:L1-L137] --contains (extracted)--> src/archivia/restoration_band_profile.py#_rms [src/archivia/restoration_band_profile.py:L42-L44]
- src/archivia/restoration_band_profile.py [src/archivia/restoration_band_profile.py:L1-L137] --contains (extracted)--> src/archivia/restoration_band_profile.py#diagnose_periodic_profile [src/archivia/restoration_band_profile.py:L77-L136]
- src/archivia/restoration_band_profile.py#_measure [src/archivia/restoration_band_profile.py:L47-L74] --calls (extracted)--> src/archivia/restoration_band_profile.py#_fold [src/archivia/restoration_band_profile.py:L9-L26]
- src/archivia/restoration_band_profile.py#_measure [src/archivia/restoration_band_profile.py:L47-L74] --calls (extracted)--> src/archivia/restoration_band_profile.py#_integrate [src/archivia/restoration_band_profile.py:L29-L39]
- src/archivia/restoration_band_profile.py#_measure [src/archivia/restoration_band_profile.py:L47-L74] --calls (extracted)--> src/archivia/restoration_band_profile.py#_rms [src/archivia/restoration_band_profile.py:L42-L44]
- src/archivia/restoration_band_profile.py#diagnose_periodic_profile [src/archivia/restoration_band_profile.py:L77-L136] --calls (extracted)--> src/archivia/restoration_band_profile.py#_measure [src/archivia/restoration_band_profile.py:L47-L74]
- tests/test_restoration_band_profile.py#PeriodicProfileTests.diagnose [tests/test_restoration_band_profile.py:L22-L25] --calls (inferred)--> src/archivia/restoration_band_profile.py#diagnose_periodic_profile [src/archivia/restoration_band_profile.py:L77-L136]
