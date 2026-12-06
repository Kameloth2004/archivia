# src/archivia/restoration_band_masks.py

## Símbolos

- src/archivia/restoration_band_masks.py [src/archivia/restoration_band_masks.py:L1-L85]
- src/archivia/restoration_band_masks.py#propose_band_mask [src/archivia/restoration_band_masks.py:L9-L84]
- src/archivia/restoration_band_masks.py#propose_band_mask.unavailable [src/archivia/restoration_band_masks.py:L42-L45]

## Relações de saída

- src/archivia/restoration_band_masks.py [src/archivia/restoration_band_masks.py:L1-L85] --contains (extracted)--> src/archivia/restoration_band_masks.py#propose_band_mask [src/archivia/restoration_band_masks.py:L9-L84]
- src/archivia/restoration_band_masks.py [src/archivia/restoration_band_masks.py:L1-L85] --imports (extracted)--> .restoration_band_diagnostics [referência não resolvida]
- src/archivia/restoration_band_masks.py [src/archivia/restoration_band_masks.py:L1-L85] --imports (extracted)--> math [referência não resolvida]
- src/archivia/restoration_band_masks.py#propose_band_mask [src/archivia/restoration_band_masks.py:L9-L84] --calls (extracted)--> src/archivia/restoration_band_masks.py#propose_band_mask.unavailable [src/archivia/restoration_band_masks.py:L42-L45]
- src/archivia/restoration_band_masks.py#propose_band_mask [src/archivia/restoration_band_masks.py:L9-L84] --calls (inferred)--> src/archivia/restoration_band_diagnostics.py#diagnose_horizontal_bands [src/archivia/restoration_band_diagnostics.py:L104-L207]
- src/archivia/restoration_band_masks.py#propose_band_mask [src/archivia/restoration_band_masks.py:L9-L84] --contains (extracted)--> src/archivia/restoration_band_masks.py#propose_band_mask.unavailable [src/archivia/restoration_band_masks.py:L42-L45]

## Relações de entrada

- src/archivia/gui_restoration.py#RestorationDialog._generate_regional_mask.operation [src/archivia/gui_restoration.py:L1366-L1368] --calls (inferred)--> src/archivia/restoration_band_masks.py#propose_band_mask [src/archivia/restoration_band_masks.py:L9-L84]
- src/archivia/restoration_band_masks.py [src/archivia/restoration_band_masks.py:L1-L85] --contains (extracted)--> src/archivia/restoration_band_masks.py#propose_band_mask [src/archivia/restoration_band_masks.py:L9-L84]
- src/archivia/restoration_band_masks.py#propose_band_mask [src/archivia/restoration_band_masks.py:L9-L84] --calls (extracted)--> src/archivia/restoration_band_masks.py#propose_band_mask.unavailable [src/archivia/restoration_band_masks.py:L42-L45]
- src/archivia/restoration_band_masks.py#propose_band_mask [src/archivia/restoration_band_masks.py:L9-L84] --contains (extracted)--> src/archivia/restoration_band_masks.py#propose_band_mask.unavailable [src/archivia/restoration_band_masks.py:L42-L45]
- tests/test_restoration_band_context.py#BandContextTests.test_automatic_proposal_pipeline [tests/test_restoration_band_context.py:L101-L113] --calls (inferred)--> src/archivia/restoration_band_masks.py#propose_band_mask [src/archivia/restoration_band_masks.py:L9-L84]
- tests/test_restoration_band_hybrid.py#BandHybridTests.setUp [tests/test_restoration_band_hybrid.py:L17-L25] --calls (inferred)--> src/archivia/restoration_band_masks.py#propose_band_mask [src/archivia/restoration_band_masks.py:L9-L84]
- tests/test_restoration_band_hybrid.py#BandHybridTests.test_rgba_and_protection [tests/test_restoration_band_hybrid.py:L73-L88] --calls (inferred)--> src/archivia/restoration_band_masks.py#propose_band_mask [src/archivia/restoration_band_masks.py:L9-L84]
- tests/test_restoration_band_masks.py#BandMaskTests.test_fractional_period [tests/test_restoration_band_masks.py:L34-L39] --calls (inferred)--> src/archivia/restoration_band_masks.py#propose_band_mask [src/archivia/restoration_band_masks.py:L9-L84]
- tests/test_restoration_band_masks.py#BandMaskTests.test_margin_and_override [tests/test_restoration_band_masks.py:L41-L49] --calls (inferred)--> src/archivia/restoration_band_masks.py#propose_band_mask [src/archivia/restoration_band_masks.py:L9-L84]
- tests/test_restoration_band_masks.py#BandMaskTests.test_no_narrow_profile_or_unsupported_period [tests/test_restoration_band_masks.py:L76-L86] --calls (inferred)--> src/archivia/restoration_band_masks.py#propose_band_mask [src/archivia/restoration_band_masks.py:L9-L84]
- tests/test_restoration_band_masks.py#BandMaskTests.test_phase_and_polarity [tests/test_restoration_band_masks.py:L21-L32] --calls (inferred)--> src/archivia/restoration_band_masks.py#propose_band_mask [src/archivia/restoration_band_masks.py:L9-L84]
- tests/test_restoration_band_masks.py#BandMaskTests.test_protection_and_alpha [tests/test_restoration_band_masks.py:L51-L66] --calls (inferred)--> src/archivia/restoration_band_masks.py#propose_band_mask [src/archivia/restoration_band_masks.py:L9-L84]
- tests/test_restoration_band_masks.py#BandMaskTests.test_unsupported_regions [tests/test_restoration_band_masks.py:L68-L74] --calls (inferred)--> src/archivia/restoration_band_masks.py#propose_band_mask [src/archivia/restoration_band_masks.py:L9-L84]
- tests/test_restoration_band_masks.py#BandMaskTests.test_validation [tests/test_restoration_band_masks.py:L95-L102] --calls (inferred)--> src/archivia/restoration_band_masks.py#propose_band_mask [src/archivia/restoration_band_masks.py:L9-L84]
- tests/test_restoration_band_masks.py#BandMaskTests.test_width_limit [tests/test_restoration_band_masks.py:L88-L93] --calls (inferred)--> src/archivia/restoration_band_masks.py#propose_band_mask [src/archivia/restoration_band_masks.py:L9-L84]
