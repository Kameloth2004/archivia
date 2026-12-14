# src/archivia/restoration_band_correct_profile.py

## Símbolos

- src/archivia/restoration_band_correct_profile.py [src/archivia/restoration_band_correct_profile.py:L1-L169]
- src/archivia/restoration_band_correct_profile.py#preview_periodic_profile_correction [src/archivia/restoration_band_correct_profile.py:L9-L168]

## Relações de saída

- src/archivia/restoration_band_correct_profile.py [src/archivia/restoration_band_correct_profile.py:L1-L169] --contains (extracted)--> src/archivia/restoration_band_correct_profile.py#preview_periodic_profile_correction [src/archivia/restoration_band_correct_profile.py:L9-L168]
- src/archivia/restoration_band_correct_profile.py [src/archivia/restoration_band_correct_profile.py:L1-L169] --imports (extracted)--> .native_bridge [referência não resolvida]
- src/archivia/restoration_band_correct_profile.py [src/archivia/restoration_band_correct_profile.py:L1-L169] --imports (extracted)--> .restoration_band_correct_local [referência não resolvida]
- src/archivia/restoration_band_correct_profile.py [src/archivia/restoration_band_correct_profile.py:L1-L169] --imports (extracted)--> .restoration_band_profile [referência não resolvida]
- src/archivia/restoration_band_correct_profile.py#preview_periodic_profile_correction [src/archivia/restoration_band_correct_profile.py:L9-L168] --calls (inferred)--> src/archivia/native_bridge.py#resolve_backend [src/archivia/native_bridge.py:L10-L17]
- src/archivia/restoration_band_correct_profile.py#preview_periodic_profile_correction [src/archivia/restoration_band_correct_profile.py:L9-L168] --calls (inferred)--> src/archivia/native_bridge.py#restoration_coefficient_nodes [src/archivia/native_bridge.py:L106-L112]
- src/archivia/restoration_band_correct_profile.py#preview_periodic_profile_correction [src/archivia/restoration_band_correct_profile.py:L9-L168] --calls (inferred)--> src/archivia/native_bridge.py#restoration_wave_field [src/archivia/native_bridge.py:L153-L173]
- src/archivia/restoration_band_correct_profile.py#preview_periodic_profile_correction [src/archivia/restoration_band_correct_profile.py:L9-L168] --calls (inferred)--> src/archivia/restoration_band_correct_local.py#_axis_weights [src/archivia/restoration_band_correct_local.py:L24-L30]
- src/archivia/restoration_band_correct_profile.py#preview_periodic_profile_correction [src/archivia/restoration_band_correct_profile.py:L9-L168] --calls (inferred)--> src/archivia/restoration_band_profile.py#diagnose_periodic_profile [src/archivia/restoration_band_profile.py:L142-L201]

## Relações de entrada

- scripts/diagnose_residual_map.py#main [scripts/diagnose_residual_map.py:L11-L42] --calls (inferred)--> src/archivia/restoration_band_correct_profile.py#preview_periodic_profile_correction [src/archivia/restoration_band_correct_profile.py:L9-L168]
- src/archivia/gui_restoration.py#RestorationDialog._preview_regional_profile.operation [src/archivia/gui_restoration.py:L1648-L1674] --calls (inferred)--> src/archivia/restoration_band_correct_profile.py#preview_periodic_profile_correction [src/archivia/restoration_band_correct_profile.py:L9-L168]
- src/archivia/restoration_band_correct_profile.py [src/archivia/restoration_band_correct_profile.py:L1-L169] --contains (extracted)--> src/archivia/restoration_band_correct_profile.py#preview_periodic_profile_correction [src/archivia/restoration_band_correct_profile.py:L9-L168]
- tests/test_periodic_measure_vectorized.py#VectorizedMeasureTests.test_integrated_diagnostic_and_preview [tests/test_periodic_measure_vectorized.py:L43-L73] --calls (inferred)--> src/archivia/restoration_band_correct_profile.py#preview_periodic_profile_correction [src/archivia/restoration_band_correct_profile.py:L9-L168]
- tests/test_restoration_band_correct_profile.py#ProfileCorrectionTests.preview [tests/test_restoration_band_correct_profile.py:L23-L26] --calls (inferred)--> src/archivia/restoration_band_correct_profile.py#preview_periodic_profile_correction [src/archivia/restoration_band_correct_profile.py:L9-L168]
