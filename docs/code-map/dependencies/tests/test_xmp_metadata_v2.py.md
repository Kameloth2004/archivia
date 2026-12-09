# tests/test_xmp_metadata_v2.py

## Símbolos

- tests/test_xmp_metadata_v2.py [tests/test_xmp_metadata_v2.py:L1-L94]
- tests/test_xmp_metadata_v2.py#XmpMetadataTests [tests/test_xmp_metadata_v2.py:L31-L89]
- tests/test_xmp_metadata_v2.py#XmpMetadataTests.test_dtd_entities_are_rejected_but_raw_is_preserved [tests/test_xmp_metadata_v2.py:L55-L62]
- tests/test_xmp_metadata_v2.py#XmpMetadataTests.test_no_whitelist_for_custom_xmp_fields [tests/test_xmp_metadata_v2.py:L43-L53]
- tests/test_xmp_metadata_v2.py#XmpMetadataTests.test_real_png_pillow_reader_decodes_structured_xmp_and_preserves_raw [tests/test_xmp_metadata_v2.py:L64-L85]
- tests/test_xmp_metadata_v2.py#XmpMetadataTests.test_structured_values_are_not_hex_or_truncated [tests/test_xmp_metadata_v2.py:L32-L41]
- tests/test_xmp_metadata_v2.py#XmpMetadataTests.test_xmp_size_limit_is_explicit [tests/test_xmp_metadata_v2.py:L87-L89]

## Relações de saída

- tests/test_xmp_metadata_v2.py [tests/test_xmp_metadata_v2.py:L1-L94] --contains (extracted)--> tests/test_xmp_metadata_v2.py#XmpMetadataTests [tests/test_xmp_metadata_v2.py:L31-L89]
- tests/test_xmp_metadata_v2.py [tests/test_xmp_metadata_v2.py:L1-L94] --imports (extracted)--> PIL [referência não resolvida]
- tests/test_xmp_metadata_v2.py [tests/test_xmp_metadata_v2.py:L1-L94] --imports (extracted)--> archivia.metadata.reader [referência não resolvida]
- tests/test_xmp_metadata_v2.py [tests/test_xmp_metadata_v2.py:L1-L94] --imports (extracted)--> archivia.metadata.xmp_reader [referência não resolvida]
- tests/test_xmp_metadata_v2.py [tests/test_xmp_metadata_v2.py:L1-L94] --imports (extracted)--> support [referência não resolvida]
- tests/test_xmp_metadata_v2.py [tests/test_xmp_metadata_v2.py:L1-L94] --imports (extracted)--> unittest [referência não resolvida]
- tests/test_xmp_metadata_v2.py [tests/test_xmp_metadata_v2.py:L1-L94] --imports (extracted)--> unittest.mock [referência não resolvida]
- tests/test_xmp_metadata_v2.py#XmpMetadataTests [tests/test_xmp_metadata_v2.py:L31-L89] --contains (extracted)--> tests/test_xmp_metadata_v2.py#XmpMetadataTests.test_dtd_entities_are_rejected_but_raw_is_preserved [tests/test_xmp_metadata_v2.py:L55-L62]
- tests/test_xmp_metadata_v2.py#XmpMetadataTests [tests/test_xmp_metadata_v2.py:L31-L89] --contains (extracted)--> tests/test_xmp_metadata_v2.py#XmpMetadataTests.test_no_whitelist_for_custom_xmp_fields [tests/test_xmp_metadata_v2.py:L43-L53]
- tests/test_xmp_metadata_v2.py#XmpMetadataTests [tests/test_xmp_metadata_v2.py:L31-L89] --contains (extracted)--> tests/test_xmp_metadata_v2.py#XmpMetadataTests.test_real_png_pillow_reader_decodes_structured_xmp_and_preserves_raw [tests/test_xmp_metadata_v2.py:L64-L85]
- tests/test_xmp_metadata_v2.py#XmpMetadataTests [tests/test_xmp_metadata_v2.py:L31-L89] --contains (extracted)--> tests/test_xmp_metadata_v2.py#XmpMetadataTests.test_structured_values_are_not_hex_or_truncated [tests/test_xmp_metadata_v2.py:L32-L41]
- tests/test_xmp_metadata_v2.py#XmpMetadataTests [tests/test_xmp_metadata_v2.py:L31-L89] --contains (extracted)--> tests/test_xmp_metadata_v2.py#XmpMetadataTests.test_xmp_size_limit_is_explicit [tests/test_xmp_metadata_v2.py:L87-L89]
- tests/test_xmp_metadata_v2.py#XmpMetadataTests.test_dtd_entities_are_rejected_but_raw_is_preserved [tests/test_xmp_metadata_v2.py:L55-L62] --calls (inferred)--> src/archivia/metadata/xmp_reader.py#parse_xmp [src/archivia/metadata/xmp_reader.py:L30-L114]
- tests/test_xmp_metadata_v2.py#XmpMetadataTests.test_dtd_entities_are_rejected_but_raw_is_preserved [tests/test_xmp_metadata_v2.py:L55-L62] --calls (inferred)--> src/archivia/metadata/xmp_reader.py#xmp_from_image_info [src/archivia/metadata/xmp_reader.py:L117-L138]
- tests/test_xmp_metadata_v2.py#XmpMetadataTests.test_no_whitelist_for_custom_xmp_fields [tests/test_xmp_metadata_v2.py:L43-L53] --calls (inferred)--> src/archivia/metadata/xmp_reader.py#parse_xmp [src/archivia/metadata/xmp_reader.py:L30-L114]
- tests/test_xmp_metadata_v2.py#XmpMetadataTests.test_real_png_pillow_reader_decodes_structured_xmp_and_preserves_raw [tests/test_xmp_metadata_v2.py:L64-L85] --calls (inferred)--> src/archivia/metadata/reader.py#format_metadata_report [src/archivia/metadata/reader.py:L307-L326]
- tests/test_xmp_metadata_v2.py#XmpMetadataTests.test_real_png_pillow_reader_decodes_structured_xmp_and_preserves_raw [tests/test_xmp_metadata_v2.py:L64-L85] --calls (inferred)--> src/archivia/metadata/reader.py#read_file_metadata [src/archivia/metadata/reader.py:L188-L277]
- tests/test_xmp_metadata_v2.py#XmpMetadataTests.test_real_png_pillow_reader_decodes_structured_xmp_and_preserves_raw [tests/test_xmp_metadata_v2.py:L64-L85] --calls (inferred)--> tests/support.py#temporary_test_directory [tests/support.py:L17-L21]
- tests/test_xmp_metadata_v2.py#XmpMetadataTests.test_structured_values_are_not_hex_or_truncated [tests/test_xmp_metadata_v2.py:L32-L41] --calls (inferred)--> src/archivia/metadata/xmp_reader.py#parse_xmp [src/archivia/metadata/xmp_reader.py:L30-L114]
- tests/test_xmp_metadata_v2.py#XmpMetadataTests.test_xmp_size_limit_is_explicit [tests/test_xmp_metadata_v2.py:L87-L89] --calls (inferred)--> src/archivia/metadata/xmp_reader.py#parse_xmp [src/archivia/metadata/xmp_reader.py:L30-L114]

## Relações de entrada

- tests/test_xmp_metadata_v2.py [tests/test_xmp_metadata_v2.py:L1-L94] --contains (extracted)--> tests/test_xmp_metadata_v2.py#XmpMetadataTests [tests/test_xmp_metadata_v2.py:L31-L89]
- tests/test_xmp_metadata_v2.py#XmpMetadataTests [tests/test_xmp_metadata_v2.py:L31-L89] --contains (extracted)--> tests/test_xmp_metadata_v2.py#XmpMetadataTests.test_dtd_entities_are_rejected_but_raw_is_preserved [tests/test_xmp_metadata_v2.py:L55-L62]
- tests/test_xmp_metadata_v2.py#XmpMetadataTests [tests/test_xmp_metadata_v2.py:L31-L89] --contains (extracted)--> tests/test_xmp_metadata_v2.py#XmpMetadataTests.test_no_whitelist_for_custom_xmp_fields [tests/test_xmp_metadata_v2.py:L43-L53]
- tests/test_xmp_metadata_v2.py#XmpMetadataTests [tests/test_xmp_metadata_v2.py:L31-L89] --contains (extracted)--> tests/test_xmp_metadata_v2.py#XmpMetadataTests.test_real_png_pillow_reader_decodes_structured_xmp_and_preserves_raw [tests/test_xmp_metadata_v2.py:L64-L85]
- tests/test_xmp_metadata_v2.py#XmpMetadataTests [tests/test_xmp_metadata_v2.py:L31-L89] --contains (extracted)--> tests/test_xmp_metadata_v2.py#XmpMetadataTests.test_structured_values_are_not_hex_or_truncated [tests/test_xmp_metadata_v2.py:L32-L41]
- tests/test_xmp_metadata_v2.py#XmpMetadataTests [tests/test_xmp_metadata_v2.py:L31-L89] --contains (extracted)--> tests/test_xmp_metadata_v2.py#XmpMetadataTests.test_xmp_size_limit_is_explicit [tests/test_xmp_metadata_v2.py:L87-L89]
