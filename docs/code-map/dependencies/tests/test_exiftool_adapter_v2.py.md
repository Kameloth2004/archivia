# tests/test_exiftool_adapter_v2.py

## Símbolos

- tests/test_exiftool_adapter_v2.py [tests/test_exiftool_adapter_v2.py:L1-L67]
- tests/test_exiftool_adapter_v2.py#ExifToolAdapterTests [tests/test_exiftool_adapter_v2.py:L13-L62]
- tests/test_exiftool_adapter_v2.py#ExifToolAdapterTests.test_groups_unknown_gps_xmp_and_duplicates_are_not_filtered [tests/test_exiftool_adapter_v2.py:L14-L45]
- tests/test_exiftool_adapter_v2.py#ExifToolAdapterTests.test_invalid_json_and_timeouts_fail_explicitly [tests/test_exiftool_adapter_v2.py:L47-L62]

## Relações de saída

- tests/test_exiftool_adapter_v2.py [tests/test_exiftool_adapter_v2.py:L1-L67] --contains (extracted)--> tests/test_exiftool_adapter_v2.py#ExifToolAdapterTests [tests/test_exiftool_adapter_v2.py:L13-L62]
- tests/test_exiftool_adapter_v2.py [tests/test_exiftool_adapter_v2.py:L1-L67] --imports (extracted)--> archivia.metadata.exiftool_adapter [referência não resolvida]
- tests/test_exiftool_adapter_v2.py [tests/test_exiftool_adapter_v2.py:L1-L67] --imports (extracted)--> json [referência não resolvida]
- tests/test_exiftool_adapter_v2.py [tests/test_exiftool_adapter_v2.py:L1-L67] --imports (extracted)--> pathlib [referência não resolvida]
- tests/test_exiftool_adapter_v2.py [tests/test_exiftool_adapter_v2.py:L1-L67] --imports (extracted)--> subprocess [referência não resolvida]
- tests/test_exiftool_adapter_v2.py [tests/test_exiftool_adapter_v2.py:L1-L67] --imports (extracted)--> unittest [referência não resolvida]
- tests/test_exiftool_adapter_v2.py [tests/test_exiftool_adapter_v2.py:L1-L67] --imports (extracted)--> unittest.mock [referência não resolvida]
- tests/test_exiftool_adapter_v2.py#ExifToolAdapterTests [tests/test_exiftool_adapter_v2.py:L13-L62] --contains (extracted)--> tests/test_exiftool_adapter_v2.py#ExifToolAdapterTests.test_groups_unknown_gps_xmp_and_duplicates_are_not_filtered [tests/test_exiftool_adapter_v2.py:L14-L45]
- tests/test_exiftool_adapter_v2.py#ExifToolAdapterTests [tests/test_exiftool_adapter_v2.py:L13-L62] --contains (extracted)--> tests/test_exiftool_adapter_v2.py#ExifToolAdapterTests.test_invalid_json_and_timeouts_fail_explicitly [tests/test_exiftool_adapter_v2.py:L47-L62]
- tests/test_exiftool_adapter_v2.py#ExifToolAdapterTests.test_groups_unknown_gps_xmp_and_duplicates_are_not_filtered [tests/test_exiftool_adapter_v2.py:L14-L45] --calls (inferred)--> src/archivia/metadata/exiftool_adapter.py#extract_exiftool [src/archivia/metadata/exiftool_adapter.py:L25-L65]
- tests/test_exiftool_adapter_v2.py#ExifToolAdapterTests.test_invalid_json_and_timeouts_fail_explicitly [tests/test_exiftool_adapter_v2.py:L47-L62] --calls (inferred)--> src/archivia/metadata/exiftool_adapter.py#extract_exiftool [src/archivia/metadata/exiftool_adapter.py:L25-L65]

## Relações de entrada

- tests/test_exiftool_adapter_v2.py [tests/test_exiftool_adapter_v2.py:L1-L67] --contains (extracted)--> tests/test_exiftool_adapter_v2.py#ExifToolAdapterTests [tests/test_exiftool_adapter_v2.py:L13-L62]
- tests/test_exiftool_adapter_v2.py#ExifToolAdapterTests [tests/test_exiftool_adapter_v2.py:L13-L62] --contains (extracted)--> tests/test_exiftool_adapter_v2.py#ExifToolAdapterTests.test_groups_unknown_gps_xmp_and_duplicates_are_not_filtered [tests/test_exiftool_adapter_v2.py:L14-L45]
- tests/test_exiftool_adapter_v2.py#ExifToolAdapterTests [tests/test_exiftool_adapter_v2.py:L13-L62] --contains (extracted)--> tests/test_exiftool_adapter_v2.py#ExifToolAdapterTests.test_invalid_json_and_timeouts_fail_explicitly [tests/test_exiftool_adapter_v2.py:L47-L62]
