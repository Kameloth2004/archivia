# src/archivia/restoration_band_local.py

## Símbolos

- src/archivia/restoration_band_local.py [src/archivia/restoration_band_local.py:L1-L159]
- src/archivia/restoration_band_local.py#_local_channel [src/archivia/restoration_band_local.py:L45-L86]
- src/archivia/restoration_band_local.py#_local_channel.coefficient [src/archivia/restoration_band_local.py:L60-L62]
- src/archivia/restoration_band_local.py#_profiles [src/archivia/restoration_band_local.py:L9-L42]
- src/archivia/restoration_band_local.py#diagnose_local_band_residual [src/archivia/restoration_band_local.py:L89-L158]

## Relações de saída

- src/archivia/restoration_band_local.py [src/archivia/restoration_band_local.py:L1-L159] --contains (extracted)--> src/archivia/restoration_band_local.py#_local_channel [src/archivia/restoration_band_local.py:L45-L86]
- src/archivia/restoration_band_local.py [src/archivia/restoration_band_local.py:L1-L159] --contains (extracted)--> src/archivia/restoration_band_local.py#_profiles [src/archivia/restoration_band_local.py:L9-L42]
- src/archivia/restoration_band_local.py [src/archivia/restoration_band_local.py:L1-L159] --contains (extracted)--> src/archivia/restoration_band_local.py#diagnose_local_band_residual [src/archivia/restoration_band_local.py:L89-L158]
- src/archivia/restoration_band_local.py [src/archivia/restoration_band_local.py:L1-L159] --imports (extracted)--> .restoration_band_diagnostics [referência não resolvida]
- src/archivia/restoration_band_local.py [src/archivia/restoration_band_local.py:L1-L159] --imports (extracted)--> math [referência não resolvida]
- src/archivia/restoration_band_local.py#_local_channel [src/archivia/restoration_band_local.py:L45-L86] --calls (extracted)--> src/archivia/restoration_band_local.py#_local_channel.coefficient [src/archivia/restoration_band_local.py:L60-L62]
- src/archivia/restoration_band_local.py#_local_channel [src/archivia/restoration_band_local.py:L45-L86] --contains (extracted)--> src/archivia/restoration_band_local.py#_local_channel.coefficient [src/archivia/restoration_band_local.py:L60-L62]
- src/archivia/restoration_band_local.py#diagnose_local_band_residual [src/archivia/restoration_band_local.py:L89-L158] --calls (extracted)--> src/archivia/restoration_band_local.py#_local_channel [src/archivia/restoration_band_local.py:L45-L86]
- src/archivia/restoration_band_local.py#diagnose_local_band_residual [src/archivia/restoration_band_local.py:L89-L158] --calls (extracted)--> src/archivia/restoration_band_local.py#_profiles [src/archivia/restoration_band_local.py:L9-L42]
- src/archivia/restoration_band_local.py#diagnose_local_band_residual [src/archivia/restoration_band_local.py:L89-L158] --calls (inferred)--> src/archivia/restoration_band_diagnostics.py#diagnose_horizontal_bands [src/archivia/restoration_band_diagnostics.py:L104-L207]

## Relações de entrada

- src/archivia/gui_restoration.py#RestorationDialog._analyze_regional_residual [src/archivia/gui_restoration.py:L1399-L1421] --calls (inferred)--> src/archivia/restoration_band_local.py#diagnose_local_band_residual [src/archivia/restoration_band_local.py:L89-L158]
- src/archivia/restoration_band_correct_local.py#_fixed_measurement [src/archivia/restoration_band_correct_local.py:L38-L80] --calls (inferred)--> src/archivia/restoration_band_local.py#_local_channel [src/archivia/restoration_band_local.py:L45-L86]
- src/archivia/restoration_band_correct_local.py#_fixed_measurement [src/archivia/restoration_band_correct_local.py:L38-L80] --calls (inferred)--> src/archivia/restoration_band_local.py#_profiles [src/archivia/restoration_band_local.py:L9-L42]
- src/archivia/restoration_band_correct_local.py#_refine_persistent [src/archivia/restoration_band_correct_local.py:L240-L313] --calls (inferred)--> src/archivia/restoration_band_local.py#_local_channel [src/archivia/restoration_band_local.py:L45-L86]
- src/archivia/restoration_band_correct_local.py#_refine_persistent [src/archivia/restoration_band_correct_local.py:L240-L313] --calls (inferred)--> src/archivia/restoration_band_local.py#_profiles [src/archivia/restoration_band_local.py:L9-L42]
- src/archivia/restoration_band_correct_local.py#preview_local_band_correction [src/archivia/restoration_band_correct_local.py:L83-L114] --calls (inferred)--> src/archivia/restoration_band_local.py#diagnose_local_band_residual [src/archivia/restoration_band_local.py:L89-L158]
- src/archivia/restoration_band_local.py [src/archivia/restoration_band_local.py:L1-L159] --contains (extracted)--> src/archivia/restoration_band_local.py#_local_channel [src/archivia/restoration_band_local.py:L45-L86]
- src/archivia/restoration_band_local.py [src/archivia/restoration_band_local.py:L1-L159] --contains (extracted)--> src/archivia/restoration_band_local.py#_profiles [src/archivia/restoration_band_local.py:L9-L42]
- src/archivia/restoration_band_local.py [src/archivia/restoration_band_local.py:L1-L159] --contains (extracted)--> src/archivia/restoration_band_local.py#diagnose_local_band_residual [src/archivia/restoration_band_local.py:L89-L158]
- src/archivia/restoration_band_local.py#_local_channel [src/archivia/restoration_band_local.py:L45-L86] --calls (extracted)--> src/archivia/restoration_band_local.py#_local_channel.coefficient [src/archivia/restoration_band_local.py:L60-L62]
- src/archivia/restoration_band_local.py#_local_channel [src/archivia/restoration_band_local.py:L45-L86] --contains (extracted)--> src/archivia/restoration_band_local.py#_local_channel.coefficient [src/archivia/restoration_band_local.py:L60-L62]
- src/archivia/restoration_band_local.py#diagnose_local_band_residual [src/archivia/restoration_band_local.py:L89-L158] --calls (extracted)--> src/archivia/restoration_band_local.py#_local_channel [src/archivia/restoration_band_local.py:L45-L86]
- src/archivia/restoration_band_local.py#diagnose_local_band_residual [src/archivia/restoration_band_local.py:L89-L158] --calls (extracted)--> src/archivia/restoration_band_local.py#_profiles [src/archivia/restoration_band_local.py:L9-L42]
- src/archivia/restoration_band_profile.py#diagnose_periodic_profile [src/archivia/restoration_band_profile.py:L94-L153] --calls (inferred)--> src/archivia/restoration_band_local.py#_profiles [src/archivia/restoration_band_local.py:L9-L42]
- tests/test_restoration_band_local.py#LocalBandTests.diagnose [tests/test_restoration_band_local.py:L20-L21] --calls (inferred)--> src/archivia/restoration_band_local.py#diagnose_local_band_residual [src/archivia/restoration_band_local.py:L89-L158]
- tests/test_restoration_band_local.py#LocalBandTests.test_validation [tests/test_restoration_band_local.py:L110-L117] --calls (inferred)--> src/archivia/restoration_band_local.py#diagnose_local_band_residual [src/archivia/restoration_band_local.py:L89-L158]
