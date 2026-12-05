# src/archivia/metadata/xmp_reader.py

## Símbolos

- src/archivia/metadata/xmp_reader.py [src/archivia/metadata/xmp_reader.py:L1-L139]
- src/archivia/metadata/xmp_reader.py#_decoded [src/archivia/metadata/xmp_reader.py:L22-L27]
- src/archivia/metadata/xmp_reader.py#is_xmp_key [src/archivia/metadata/xmp_reader.py:L18-L19]
- src/archivia/metadata/xmp_reader.py#parse_xmp [src/archivia/metadata/xmp_reader.py:L30-L114]
- src/archivia/metadata/xmp_reader.py#parse_xmp.qname [src/archivia/metadata/xmp_reader.py:L60-L65]
- src/archivia/metadata/xmp_reader.py#xmp_from_image_info [src/archivia/metadata/xmp_reader.py:L117-L138]

## Relações de saída

- src/archivia/metadata/xmp_reader.py [src/archivia/metadata/xmp_reader.py:L1-L139] --contains (extracted)--> src/archivia/metadata/xmp_reader.py#_decoded [src/archivia/metadata/xmp_reader.py:L22-L27]
- src/archivia/metadata/xmp_reader.py [src/archivia/metadata/xmp_reader.py:L1-L139] --contains (extracted)--> src/archivia/metadata/xmp_reader.py#is_xmp_key [src/archivia/metadata/xmp_reader.py:L18-L19]
- src/archivia/metadata/xmp_reader.py [src/archivia/metadata/xmp_reader.py:L1-L139] --contains (extracted)--> src/archivia/metadata/xmp_reader.py#parse_xmp [src/archivia/metadata/xmp_reader.py:L30-L114]
- src/archivia/metadata/xmp_reader.py [src/archivia/metadata/xmp_reader.py:L1-L139] --contains (extracted)--> src/archivia/metadata/xmp_reader.py#xmp_from_image_info [src/archivia/metadata/xmp_reader.py:L117-L138]
- src/archivia/metadata/xmp_reader.py [src/archivia/metadata/xmp_reader.py:L1-L139] --imports (extracted)--> io [referência não resolvida]
- src/archivia/metadata/xmp_reader.py [src/archivia/metadata/xmp_reader.py:L1-L139] --imports (extracted)--> typing [referência não resolvida]
- src/archivia/metadata/xmp_reader.py#parse_xmp [src/archivia/metadata/xmp_reader.py:L30-L114] --calls (extracted)--> src/archivia/metadata/xmp_reader.py#_decoded [src/archivia/metadata/xmp_reader.py:L22-L27]
- src/archivia/metadata/xmp_reader.py#parse_xmp [src/archivia/metadata/xmp_reader.py:L30-L114] --calls (extracted)--> src/archivia/metadata/xmp_reader.py#parse_xmp.qname [src/archivia/metadata/xmp_reader.py:L60-L65]
- src/archivia/metadata/xmp_reader.py#parse_xmp [src/archivia/metadata/xmp_reader.py:L30-L114] --contains (extracted)--> src/archivia/metadata/xmp_reader.py#parse_xmp.qname [src/archivia/metadata/xmp_reader.py:L60-L65]
- src/archivia/metadata/xmp_reader.py#xmp_from_image_info [src/archivia/metadata/xmp_reader.py:L117-L138] --calls (extracted)--> src/archivia/metadata/xmp_reader.py#_decoded [src/archivia/metadata/xmp_reader.py:L22-L27]
- src/archivia/metadata/xmp_reader.py#xmp_from_image_info [src/archivia/metadata/xmp_reader.py:L117-L138] --calls (extracted)--> src/archivia/metadata/xmp_reader.py#is_xmp_key [src/archivia/metadata/xmp_reader.py:L18-L19]
- src/archivia/metadata/xmp_reader.py#xmp_from_image_info [src/archivia/metadata/xmp_reader.py:L117-L138] --calls (extracted)--> src/archivia/metadata/xmp_reader.py#parse_xmp [src/archivia/metadata/xmp_reader.py:L30-L114]

## Relações de entrada

- src/archivia/metadata/reader.py#_image_groups [src/archivia/metadata/reader.py:L58-L174] --calls (inferred)--> src/archivia/metadata/xmp_reader.py#is_xmp_key [src/archivia/metadata/xmp_reader.py:L18-L19]
- src/archivia/metadata/reader.py#_image_groups [src/archivia/metadata/reader.py:L58-L174] --calls (inferred)--> src/archivia/metadata/xmp_reader.py#xmp_from_image_info [src/archivia/metadata/xmp_reader.py:L117-L138]
- src/archivia/metadata/reader.py#_raw_xmp_sections [src/archivia/metadata/reader.py:L177-L185] --calls (inferred)--> src/archivia/metadata/xmp_reader.py#xmp_from_image_info [src/archivia/metadata/xmp_reader.py:L117-L138]
- src/archivia/metadata/xmp_reader.py [src/archivia/metadata/xmp_reader.py:L1-L139] --contains (extracted)--> src/archivia/metadata/xmp_reader.py#_decoded [src/archivia/metadata/xmp_reader.py:L22-L27]
- src/archivia/metadata/xmp_reader.py [src/archivia/metadata/xmp_reader.py:L1-L139] --contains (extracted)--> src/archivia/metadata/xmp_reader.py#is_xmp_key [src/archivia/metadata/xmp_reader.py:L18-L19]
- src/archivia/metadata/xmp_reader.py [src/archivia/metadata/xmp_reader.py:L1-L139] --contains (extracted)--> src/archivia/metadata/xmp_reader.py#parse_xmp [src/archivia/metadata/xmp_reader.py:L30-L114]
- src/archivia/metadata/xmp_reader.py [src/archivia/metadata/xmp_reader.py:L1-L139] --contains (extracted)--> src/archivia/metadata/xmp_reader.py#xmp_from_image_info [src/archivia/metadata/xmp_reader.py:L117-L138]
- src/archivia/metadata/xmp_reader.py#parse_xmp [src/archivia/metadata/xmp_reader.py:L30-L114] --calls (extracted)--> src/archivia/metadata/xmp_reader.py#_decoded [src/archivia/metadata/xmp_reader.py:L22-L27]
- src/archivia/metadata/xmp_reader.py#parse_xmp [src/archivia/metadata/xmp_reader.py:L30-L114] --calls (extracted)--> src/archivia/metadata/xmp_reader.py#parse_xmp.qname [src/archivia/metadata/xmp_reader.py:L60-L65]
- src/archivia/metadata/xmp_reader.py#parse_xmp [src/archivia/metadata/xmp_reader.py:L30-L114] --contains (extracted)--> src/archivia/metadata/xmp_reader.py#parse_xmp.qname [src/archivia/metadata/xmp_reader.py:L60-L65]
- src/archivia/metadata/xmp_reader.py#xmp_from_image_info [src/archivia/metadata/xmp_reader.py:L117-L138] --calls (extracted)--> src/archivia/metadata/xmp_reader.py#_decoded [src/archivia/metadata/xmp_reader.py:L22-L27]
- src/archivia/metadata/xmp_reader.py#xmp_from_image_info [src/archivia/metadata/xmp_reader.py:L117-L138] --calls (extracted)--> src/archivia/metadata/xmp_reader.py#is_xmp_key [src/archivia/metadata/xmp_reader.py:L18-L19]
- src/archivia/metadata/xmp_reader.py#xmp_from_image_info [src/archivia/metadata/xmp_reader.py:L117-L138] --calls (extracted)--> src/archivia/metadata/xmp_reader.py#parse_xmp [src/archivia/metadata/xmp_reader.py:L30-L114]
- tests/test_xmp_metadata_v2.py#XmpMetadataTests.test_dtd_entities_are_rejected_but_raw_is_preserved [tests/test_xmp_metadata_v2.py:L55-L62] --calls (inferred)--> src/archivia/metadata/xmp_reader.py#parse_xmp [src/archivia/metadata/xmp_reader.py:L30-L114]
- tests/test_xmp_metadata_v2.py#XmpMetadataTests.test_dtd_entities_are_rejected_but_raw_is_preserved [tests/test_xmp_metadata_v2.py:L55-L62] --calls (inferred)--> src/archivia/metadata/xmp_reader.py#xmp_from_image_info [src/archivia/metadata/xmp_reader.py:L117-L138]
- tests/test_xmp_metadata_v2.py#XmpMetadataTests.test_no_whitelist_for_custom_xmp_fields [tests/test_xmp_metadata_v2.py:L43-L53] --calls (inferred)--> src/archivia/metadata/xmp_reader.py#parse_xmp [src/archivia/metadata/xmp_reader.py:L30-L114]
- tests/test_xmp_metadata_v2.py#XmpMetadataTests.test_structured_values_are_not_hex_or_truncated [tests/test_xmp_metadata_v2.py:L32-L41] --calls (inferred)--> src/archivia/metadata/xmp_reader.py#parse_xmp [src/archivia/metadata/xmp_reader.py:L30-L114]
- tests/test_xmp_metadata_v2.py#XmpMetadataTests.test_xmp_size_limit_is_explicit [tests/test_xmp_metadata_v2.py:L87-L89] --calls (inferred)--> src/archivia/metadata/xmp_reader.py#parse_xmp [src/archivia/metadata/xmp_reader.py:L30-L114]
