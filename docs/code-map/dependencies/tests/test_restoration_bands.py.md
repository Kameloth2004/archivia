# tests/test_restoration_bands.py

## Símbolos

- tests/test_restoration_bands.py [tests/test_restoration_bands.py:L1-L85]
- tests/test_restoration_bands.py#InterpolationTests [tests/test_restoration_bands.py:L47-L84]
- tests/test_restoration_bands.py#InterpolationTests.test_exact_linear_gradient_recovery [tests/test_restoration_bands.py:L48-L57]
- tests/test_restoration_bands.py#InterpolationTests.test_skips_edges_wide_and_protected_runs [tests/test_restoration_bands.py:L59-L73]
- tests/test_restoration_bands.py#InterpolationTests.test_strength_and_invalid_masks [tests/test_restoration_bands.py:L75-L84]
- tests/test_restoration_bands.py#ResidualBandTests [tests/test_restoration_bands.py:L11-L43]
- tests/test_restoration_bands.py#ResidualBandTests.test_invalid_parameters [tests/test_restoration_bands.py:L39-L43]
- tests/test_restoration_bands.py#ResidualBandTests.test_irregular_bands_on_gradient [tests/test_restoration_bands.py:L12-L21]
- tests/test_restoration_bands.py#ResidualBandTests.test_neutral_and_smooth_gradient [tests/test_restoration_bands.py:L32-L37]
- tests/test_restoration_bands.py#ResidualBandTests.test_rgb_protection_and_shift_limit [tests/test_restoration_bands.py:L23-L30]

## Relações de saída

- tests/test_restoration_bands.py [tests/test_restoration_bands.py:L1-L85] --contains (extracted)--> tests/test_restoration_bands.py#InterpolationTests [tests/test_restoration_bands.py:L47-L84]
- tests/test_restoration_bands.py [tests/test_restoration_bands.py:L1-L85] --contains (extracted)--> tests/test_restoration_bands.py#ResidualBandTests [tests/test_restoration_bands.py:L11-L43]
- tests/test_restoration_bands.py [tests/test_restoration_bands.py:L1-L85] --imports (extracted)--> archivia.restoration [referência não resolvida]
- tests/test_restoration_bands.py [tests/test_restoration_bands.py:L1-L85] --imports (extracted)--> unittest [referência não resolvida]
- tests/test_restoration_bands.py#InterpolationTests [tests/test_restoration_bands.py:L47-L84] --contains (extracted)--> tests/test_restoration_bands.py#InterpolationTests.test_exact_linear_gradient_recovery [tests/test_restoration_bands.py:L48-L57]
- tests/test_restoration_bands.py#InterpolationTests [tests/test_restoration_bands.py:L47-L84] --contains (extracted)--> tests/test_restoration_bands.py#InterpolationTests.test_skips_edges_wide_and_protected_runs [tests/test_restoration_bands.py:L59-L73]
- tests/test_restoration_bands.py#InterpolationTests [tests/test_restoration_bands.py:L47-L84] --contains (extracted)--> tests/test_restoration_bands.py#InterpolationTests.test_strength_and_invalid_masks [tests/test_restoration_bands.py:L75-L84]
- tests/test_restoration_bands.py#InterpolationTests.test_exact_linear_gradient_recovery [tests/test_restoration_bands.py:L48-L57] --calls (inferred)--> src/archivia/restoration.py#interpolate_horizontal_damage [src/archivia/restoration.py:L547-L587]
- tests/test_restoration_bands.py#InterpolationTests.test_skips_edges_wide_and_protected_runs [tests/test_restoration_bands.py:L59-L73] --calls (inferred)--> src/archivia/restoration.py#interpolate_horizontal_damage [src/archivia/restoration.py:L547-L587]
- tests/test_restoration_bands.py#InterpolationTests.test_strength_and_invalid_masks [tests/test_restoration_bands.py:L75-L84] --calls (inferred)--> src/archivia/restoration.py#interpolate_horizontal_damage [src/archivia/restoration.py:L547-L587]
- tests/test_restoration_bands.py#ResidualBandTests [tests/test_restoration_bands.py:L11-L43] --contains (extracted)--> tests/test_restoration_bands.py#ResidualBandTests.test_invalid_parameters [tests/test_restoration_bands.py:L39-L43]
- tests/test_restoration_bands.py#ResidualBandTests [tests/test_restoration_bands.py:L11-L43] --contains (extracted)--> tests/test_restoration_bands.py#ResidualBandTests.test_irregular_bands_on_gradient [tests/test_restoration_bands.py:L12-L21]
- tests/test_restoration_bands.py#ResidualBandTests [tests/test_restoration_bands.py:L11-L43] --contains (extracted)--> tests/test_restoration_bands.py#ResidualBandTests.test_neutral_and_smooth_gradient [tests/test_restoration_bands.py:L32-L37]
- tests/test_restoration_bands.py#ResidualBandTests [tests/test_restoration_bands.py:L11-L43] --contains (extracted)--> tests/test_restoration_bands.py#ResidualBandTests.test_rgb_protection_and_shift_limit [tests/test_restoration_bands.py:L23-L30]
- tests/test_restoration_bands.py#ResidualBandTests.test_invalid_parameters [tests/test_restoration_bands.py:L39-L43] --calls (inferred)--> src/archivia/restoration.py#reduce_residual_bands [src/archivia/restoration.py:L509-L544]
- tests/test_restoration_bands.py#ResidualBandTests.test_irregular_bands_on_gradient [tests/test_restoration_bands.py:L12-L21] --calls (inferred)--> src/archivia/restoration.py#reduce_residual_bands [src/archivia/restoration.py:L509-L544]
- tests/test_restoration_bands.py#ResidualBandTests.test_neutral_and_smooth_gradient [tests/test_restoration_bands.py:L32-L37] --calls (inferred)--> src/archivia/restoration.py#reduce_residual_bands [src/archivia/restoration.py:L509-L544]
- tests/test_restoration_bands.py#ResidualBandTests.test_rgb_protection_and_shift_limit [tests/test_restoration_bands.py:L23-L30] --calls (inferred)--> src/archivia/restoration.py#reduce_residual_bands [src/archivia/restoration.py:L509-L544]

## Relações de entrada

- tests/test_restoration_bands.py [tests/test_restoration_bands.py:L1-L85] --contains (extracted)--> tests/test_restoration_bands.py#InterpolationTests [tests/test_restoration_bands.py:L47-L84]
- tests/test_restoration_bands.py [tests/test_restoration_bands.py:L1-L85] --contains (extracted)--> tests/test_restoration_bands.py#ResidualBandTests [tests/test_restoration_bands.py:L11-L43]
- tests/test_restoration_bands.py#InterpolationTests [tests/test_restoration_bands.py:L47-L84] --contains (extracted)--> tests/test_restoration_bands.py#InterpolationTests.test_exact_linear_gradient_recovery [tests/test_restoration_bands.py:L48-L57]
- tests/test_restoration_bands.py#InterpolationTests [tests/test_restoration_bands.py:L47-L84] --contains (extracted)--> tests/test_restoration_bands.py#InterpolationTests.test_skips_edges_wide_and_protected_runs [tests/test_restoration_bands.py:L59-L73]
- tests/test_restoration_bands.py#InterpolationTests [tests/test_restoration_bands.py:L47-L84] --contains (extracted)--> tests/test_restoration_bands.py#InterpolationTests.test_strength_and_invalid_masks [tests/test_restoration_bands.py:L75-L84]
- tests/test_restoration_bands.py#ResidualBandTests [tests/test_restoration_bands.py:L11-L43] --contains (extracted)--> tests/test_restoration_bands.py#ResidualBandTests.test_invalid_parameters [tests/test_restoration_bands.py:L39-L43]
- tests/test_restoration_bands.py#ResidualBandTests [tests/test_restoration_bands.py:L11-L43] --contains (extracted)--> tests/test_restoration_bands.py#ResidualBandTests.test_irregular_bands_on_gradient [tests/test_restoration_bands.py:L12-L21]
- tests/test_restoration_bands.py#ResidualBandTests [tests/test_restoration_bands.py:L11-L43] --contains (extracted)--> tests/test_restoration_bands.py#ResidualBandTests.test_neutral_and_smooth_gradient [tests/test_restoration_bands.py:L32-L37]
- tests/test_restoration_bands.py#ResidualBandTests [tests/test_restoration_bands.py:L11-L43] --contains (extracted)--> tests/test_restoration_bands.py#ResidualBandTests.test_rgb_protection_and_shift_limit [tests/test_restoration_bands.py:L23-L30]
