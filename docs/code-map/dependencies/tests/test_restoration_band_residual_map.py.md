# tests/test_restoration_band_residual_map.py

## Símbolos

- tests/test_restoration_band_residual_map.py [tests/test_restoration_band_residual_map.py:L1-L45]
- tests/test_restoration_band_residual_map.py#ResidualMapTests [tests/test_restoration_band_residual_map.py:L12-L44]
- tests/test_restoration_band_residual_map.py#ResidualMapTests.test_local_residual_and_read_only [tests/test_restoration_band_residual_map.py:L13-L33]
- tests/test_restoration_band_residual_map.py#ResidualMapTests.test_mask_and_validation [tests/test_restoration_band_residual_map.py:L35-L44]

## Relações de saída

- tests/test_restoration_band_residual_map.py [tests/test_restoration_band_residual_map.py:L1-L45] --contains (extracted)--> tests/test_restoration_band_residual_map.py#ResidualMapTests [tests/test_restoration_band_residual_map.py:L12-L44]
- tests/test_restoration_band_residual_map.py [tests/test_restoration_band_residual_map.py:L1-L45] --imports (extracted)--> archivia.restoration_band_residual_map [referência não resolvida]
- tests/test_restoration_band_residual_map.py [tests/test_restoration_band_residual_map.py:L1-L45] --imports (extracted)--> json [referência não resolvida]
- tests/test_restoration_band_residual_map.py [tests/test_restoration_band_residual_map.py:L1-L45] --imports (extracted)--> unittest [referência não resolvida]
- tests/test_restoration_band_residual_map.py#ResidualMapTests [tests/test_restoration_band_residual_map.py:L12-L44] --contains (extracted)--> tests/test_restoration_band_residual_map.py#ResidualMapTests.test_local_residual_and_read_only [tests/test_restoration_band_residual_map.py:L13-L33]
- tests/test_restoration_band_residual_map.py#ResidualMapTests [tests/test_restoration_band_residual_map.py:L12-L44] --contains (extracted)--> tests/test_restoration_band_residual_map.py#ResidualMapTests.test_mask_and_validation [tests/test_restoration_band_residual_map.py:L35-L44]
- tests/test_restoration_band_residual_map.py#ResidualMapTests.test_local_residual_and_read_only [tests/test_restoration_band_residual_map.py:L13-L33] --calls (inferred)--> src/archivia/restoration_band_residual_map.py#compare_periodic_residuals [src/archivia/restoration_band_residual_map.py:L6-L60]
- tests/test_restoration_band_residual_map.py#ResidualMapTests.test_mask_and_validation [tests/test_restoration_band_residual_map.py:L35-L44] --calls (inferred)--> src/archivia/restoration_band_residual_map.py#compare_periodic_residuals [src/archivia/restoration_band_residual_map.py:L6-L60]

## Relações de entrada

- tests/test_restoration_band_residual_map.py [tests/test_restoration_band_residual_map.py:L1-L45] --contains (extracted)--> tests/test_restoration_band_residual_map.py#ResidualMapTests [tests/test_restoration_band_residual_map.py:L12-L44]
- tests/test_restoration_band_residual_map.py#ResidualMapTests [tests/test_restoration_band_residual_map.py:L12-L44] --contains (extracted)--> tests/test_restoration_band_residual_map.py#ResidualMapTests.test_local_residual_and_read_only [tests/test_restoration_band_residual_map.py:L13-L33]
- tests/test_restoration_band_residual_map.py#ResidualMapTests [tests/test_restoration_band_residual_map.py:L12-L44] --contains (extracted)--> tests/test_restoration_band_residual_map.py#ResidualMapTests.test_mask_and_validation [tests/test_restoration_band_residual_map.py:L35-L44]
