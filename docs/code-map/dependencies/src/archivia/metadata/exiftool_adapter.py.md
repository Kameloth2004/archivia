# src/archivia/metadata/exiftool_adapter.py

## Símbolos

- src/archivia/metadata/exiftool_adapter.py [src/archivia/metadata/exiftool_adapter.py:L1-L66]
- src/archivia/metadata/exiftool_adapter.py#available_exiftool [src/archivia/metadata/exiftool_adapter.py:L20-L22]
- src/archivia/metadata/exiftool_adapter.py#extract_exiftool [src/archivia/metadata/exiftool_adapter.py:L25-L65]

## Relações de saída

- src/archivia/metadata/exiftool_adapter.py [src/archivia/metadata/exiftool_adapter.py:L1-L66] --contains (extracted)--> src/archivia/metadata/exiftool_adapter.py#available_exiftool [src/archivia/metadata/exiftool_adapter.py:L20-L22]
- src/archivia/metadata/exiftool_adapter.py [src/archivia/metadata/exiftool_adapter.py:L1-L66] --contains (extracted)--> src/archivia/metadata/exiftool_adapter.py#extract_exiftool [src/archivia/metadata/exiftool_adapter.py:L25-L65]
- src/archivia/metadata/exiftool_adapter.py [src/archivia/metadata/exiftool_adapter.py:L1-L66] --imports (extracted)--> json [referência não resolvida]
- src/archivia/metadata/exiftool_adapter.py [src/archivia/metadata/exiftool_adapter.py:L1-L66] --imports (extracted)--> pathlib [referência não resolvida]
- src/archivia/metadata/exiftool_adapter.py [src/archivia/metadata/exiftool_adapter.py:L1-L66] --imports (extracted)--> shutil [referência não resolvida]
- src/archivia/metadata/exiftool_adapter.py [src/archivia/metadata/exiftool_adapter.py:L1-L66] --imports (extracted)--> subprocess [referência não resolvida]
- src/archivia/metadata/exiftool_adapter.py [src/archivia/metadata/exiftool_adapter.py:L1-L66] --imports (extracted)--> typing [referência não resolvida]

## Relações de entrada

- src/archivia/metadata/exiftool_adapter.py [src/archivia/metadata/exiftool_adapter.py:L1-L66] --contains (extracted)--> src/archivia/metadata/exiftool_adapter.py#available_exiftool [src/archivia/metadata/exiftool_adapter.py:L20-L22]
- src/archivia/metadata/exiftool_adapter.py [src/archivia/metadata/exiftool_adapter.py:L1-L66] --contains (extracted)--> src/archivia/metadata/exiftool_adapter.py#extract_exiftool [src/archivia/metadata/exiftool_adapter.py:L25-L65]
- src/archivia/metadata/reader.py#read_file_metadata [src/archivia/metadata/reader.py:L188-L277] --calls (inferred)--> src/archivia/metadata/exiftool_adapter.py#available_exiftool [src/archivia/metadata/exiftool_adapter.py:L20-L22]
- src/archivia/metadata/reader.py#read_file_metadata [src/archivia/metadata/reader.py:L188-L277] --calls (inferred)--> src/archivia/metadata/exiftool_adapter.py#extract_exiftool [src/archivia/metadata/exiftool_adapter.py:L25-L65]
- tests/test_exiftool_adapter_v2.py#ExifToolAdapterTests.test_groups_unknown_gps_xmp_and_duplicates_are_not_filtered [tests/test_exiftool_adapter_v2.py:L14-L45] --calls (inferred)--> src/archivia/metadata/exiftool_adapter.py#extract_exiftool [src/archivia/metadata/exiftool_adapter.py:L25-L65]
- tests/test_exiftool_adapter_v2.py#ExifToolAdapterTests.test_invalid_json_and_timeouts_fail_explicitly [tests/test_exiftool_adapter_v2.py:L47-L62] --calls (inferred)--> src/archivia/metadata/exiftool_adapter.py#extract_exiftool [src/archivia/metadata/exiftool_adapter.py:L25-L65]
