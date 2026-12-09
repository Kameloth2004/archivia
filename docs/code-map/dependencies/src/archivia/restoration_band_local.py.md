# src/archivia/restoration_band_local.py

## Símbolos

- src/archivia/restoration_band_local.py [src/archivia/restoration_band_local.py:L1-L160]
- src/archivia/restoration_band_local.py#_local_channel [src/archivia/restoration_band_local.py:L46-L87]
- src/archivia/restoration_band_local.py#_local_channel.coefficient [src/archivia/restoration_band_local.py:L61-L63]
- src/archivia/restoration_band_local.py#_profiles [src/archivia/restoration_band_local.py:L10-L43]
- src/archivia/restoration_band_local.py#diagnose_local_band_residual [src/archivia/restoration_band_local.py:L90-L159]

## Relações de saída

- src/archivia/restoration_band_local.py [src/archivia/restoration_band_local.py:L1-L160] --contains (extracted)--> src/archivia/restoration_band_local.py#_local_channel [src/archivia/restoration_band_local.py:L46-L87]
- src/archivia/restoration_band_local.py [src/archivia/restoration_band_local.py:L1-L160] --contains (extracted)--> src/archivia/restoration_band_local.py#_profiles [src/archivia/restoration_band_local.py:L10-L43]
- src/archivia/restoration_band_local.py [src/archivia/restoration_band_local.py:L1-L160] --contains (extracted)--> src/archivia/restoration_band_local.py#diagnose_local_band_residual [src/archivia/restoration_band_local.py:L90-L159]
- src/archivia/restoration_band_local.py [src/archivia/restoration_band_local.py:L1-L160] --imports (extracted)--> .native_bridge [referência não resolvida]
- src/archivia/restoration_band_local.py [src/archivia/restoration_band_local.py:L1-L160] --imports (extracted)--> .restoration_band_diagnostics [referência não resolvida]
- src/archivia/restoration_band_local.py [src/archivia/restoration_band_local.py:L1-L160] --imports (extracted)--> math [referência não resolvida]
- src/archivia/restoration_band_local.py#_local_channel [src/archivia/restoration_band_local.py:L46-L87] --calls (extracted)--> src/archivia/restoration_band_local.py#_local_channel.coefficient [src/archivia/restoration_band_local.py:L61-L63]
- src/archivia/restoration_band_local.py#_local_channel [src/archivia/restoration_band_local.py:L46-L87] --contains (extracted)--> src/archivia/restoration_band_local.py#_local_channel.coefficient [src/archivia/restoration_band_local.py:L61-L63]
- src/archivia/restoration_band_local.py#diagnose_local_band_residual [src/archivia/restoration_band_local.py:L90-L159] --calls (extracted)--> src/archivia/restoration_band_local.py#_local_channel [src/archivia/restoration_band_local.py:L46-L87]
- src/archivia/restoration_band_local.py#diagnose_local_band_residual [src/archivia/restoration_band_local.py:L90-L159] --calls (inferred)--> src/archivia/native_bridge.py#restoration_profiles [src/archivia/native_bridge.py:L74-L80]
- src/archivia/restoration_band_local.py#diagnose_local_band_residual [src/archivia/restoration_band_local.py:L90-L159] --calls (inferred)--> src/archivia/restoration_band_diagnostics.py#diagnose_horizontal_bands [src/archivia/restoration_band_diagnostics.py:L104-L207]

## Relações de entrada

- scripts/benchmark_periodic_measure.py#main [scripts/benchmark_periodic_measure.py:L12-L64] --calls (inferred)--> src/archivia/restoration_band_local.py#_profiles [src/archivia/restoration_band_local.py:L10-L43]
- src/archivia/gui_restoration.py#RestorationDialog._analyze_regional_residual [src/archivia/gui_restoration.py:L1440-L1462] --calls (inferred)--> src/archivia/restoration_band_local.py#diagnose_local_band_residual [src/archivia/restoration_band_local.py:L90-L159]
- src/archivia/native_bridge.py#extract_profiles [src/archivia/native_bridge.py:L35-L66] --calls (inferred)--> src/archivia/restoration_band_local.py#_profiles [src/archivia/restoration_band_local.py:L10-L43]
- src/archivia/native_bridge.py#restoration_profiles [src/archivia/native_bridge.py:L74-L80] --calls (inferred)--> src/archivia/restoration_band_local.py#_profiles [src/archivia/restoration_band_local.py:L10-L43]
- src/archivia/restoration_band_correct_local.py#_fixed_measurement [src/archivia/restoration_band_correct_local.py:L40-L82] --calls (inferred)--> src/archivia/restoration_band_local.py#_local_channel [src/archivia/restoration_band_local.py:L46-L87]
- src/archivia/restoration_band_correct_local.py#_refine_persistent [src/archivia/restoration_band_correct_local.py:L245-L318] --calls (inferred)--> src/archivia/restoration_band_local.py#_local_channel [src/archivia/restoration_band_local.py:L46-L87]
- src/archivia/restoration_band_correct_local.py#preview_local_band_correction [src/archivia/restoration_band_correct_local.py:L85-L117] --calls (inferred)--> src/archivia/restoration_band_local.py#diagnose_local_band_residual [src/archivia/restoration_band_local.py:L90-L159]
- src/archivia/restoration_band_local.py [src/archivia/restoration_band_local.py:L1-L160] --contains (extracted)--> src/archivia/restoration_band_local.py#_local_channel [src/archivia/restoration_band_local.py:L46-L87]
- src/archivia/restoration_band_local.py [src/archivia/restoration_band_local.py:L1-L160] --contains (extracted)--> src/archivia/restoration_band_local.py#_profiles [src/archivia/restoration_band_local.py:L10-L43]
- src/archivia/restoration_band_local.py [src/archivia/restoration_band_local.py:L1-L160] --contains (extracted)--> src/archivia/restoration_band_local.py#diagnose_local_band_residual [src/archivia/restoration_band_local.py:L90-L159]
- src/archivia/restoration_band_local.py#_local_channel [src/archivia/restoration_band_local.py:L46-L87] --calls (extracted)--> src/archivia/restoration_band_local.py#_local_channel.coefficient [src/archivia/restoration_band_local.py:L61-L63]
- src/archivia/restoration_band_local.py#_local_channel [src/archivia/restoration_band_local.py:L46-L87] --contains (extracted)--> src/archivia/restoration_band_local.py#_local_channel.coefficient [src/archivia/restoration_band_local.py:L61-L63]
- src/archivia/restoration_band_local.py#diagnose_local_band_residual [src/archivia/restoration_band_local.py:L90-L159] --calls (extracted)--> src/archivia/restoration_band_local.py#_local_channel [src/archivia/restoration_band_local.py:L46-L87]
- tests/test_restoration_band_local.py#LocalBandTests.diagnose [tests/test_restoration_band_local.py:L20-L21] --calls (inferred)--> src/archivia/restoration_band_local.py#diagnose_local_band_residual [src/archivia/restoration_band_local.py:L90-L159]
- tests/test_restoration_band_local.py#LocalBandTests.test_validation [tests/test_restoration_band_local.py:L110-L117] --calls (inferred)--> src/archivia/restoration_band_local.py#diagnose_local_band_residual [src/archivia/restoration_band_local.py:L90-L159]
