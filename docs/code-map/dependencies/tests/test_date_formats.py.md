# tests/test_date_formats.py

## Símbolos

- tests/test_date_formats.py [tests/test_date_formats.py:L1-L64]
- tests/test_date_formats.py#DateFormatsTests [tests/test_date_formats.py:L8-L59]
- tests/test_date_formats.py#DateFormatsTests.test_display_timestamp_in_utc [tests/test_date_formats.py:L40-L44]
- tests/test_date_formats.py#DateFormatsTests.test_empty_date_and_reject_invalid_or_ambiguous [tests/test_date_formats.py:L46-L59]
- tests/test_date_formats.py#DateFormatsTests.test_masked_blank_fields_and_incomplete_dates [tests/test_date_formats.py:L28-L38]
- tests/test_date_formats.py#DateFormatsTests.test_masks_insert_locale_separators [tests/test_date_formats.py:L20-L26]
- tests/test_date_formats.py#DateFormatsTests.test_parse_formats_into_same_iso_day [tests/test_date_formats.py:L9-L18]

## Relações de saída

- tests/test_date_formats.py [tests/test_date_formats.py:L1-L64] --contains (extracted)--> tests/test_date_formats.py#DateFormatsTests [tests/test_date_formats.py:L8-L59]
- tests/test_date_formats.py [tests/test_date_formats.py:L1-L64] --imports (extracted)--> archivia.date_formats [referência não resolvida]
- tests/test_date_formats.py [tests/test_date_formats.py:L1-L64] --imports (extracted)--> unittest [referência não resolvida]
- tests/test_date_formats.py#DateFormatsTests [tests/test_date_formats.py:L8-L59] --contains (extracted)--> tests/test_date_formats.py#DateFormatsTests.test_display_timestamp_in_utc [tests/test_date_formats.py:L40-L44]
- tests/test_date_formats.py#DateFormatsTests [tests/test_date_formats.py:L8-L59] --contains (extracted)--> tests/test_date_formats.py#DateFormatsTests.test_empty_date_and_reject_invalid_or_ambiguous [tests/test_date_formats.py:L46-L59]
- tests/test_date_formats.py#DateFormatsTests [tests/test_date_formats.py:L8-L59] --contains (extracted)--> tests/test_date_formats.py#DateFormatsTests.test_masked_blank_fields_and_incomplete_dates [tests/test_date_formats.py:L28-L38]
- tests/test_date_formats.py#DateFormatsTests [tests/test_date_formats.py:L8-L59] --contains (extracted)--> tests/test_date_formats.py#DateFormatsTests.test_masks_insert_locale_separators [tests/test_date_formats.py:L20-L26]
- tests/test_date_formats.py#DateFormatsTests [tests/test_date_formats.py:L8-L59] --contains (extracted)--> tests/test_date_formats.py#DateFormatsTests.test_parse_formats_into_same_iso_day [tests/test_date_formats.py:L9-L18]
- tests/test_date_formats.py#DateFormatsTests.test_display_timestamp_in_utc [tests/test_date_formats.py:L40-L44] --calls (inferred)--> src/archivia/date_formats.py#display_timestamp [src/archivia/date_formats.py:L64-L71]
- tests/test_date_formats.py#DateFormatsTests.test_empty_date_and_reject_invalid_or_ambiguous [tests/test_date_formats.py:L46-L59] --calls (inferred)--> src/archivia/date_formats.py#parse_user_date [src/archivia/date_formats.py:L36-L53]
- tests/test_date_formats.py#DateFormatsTests.test_masked_blank_fields_and_incomplete_dates [tests/test_date_formats.py:L28-L38] --calls (inferred)--> src/archivia/date_formats.py#is_empty_date_field [src/archivia/date_formats.py:L27-L33]
- tests/test_date_formats.py#DateFormatsTests.test_masked_blank_fields_and_incomplete_dates [tests/test_date_formats.py:L28-L38] --calls (inferred)--> src/archivia/date_formats.py#parse_user_date [src/archivia/date_formats.py:L36-L53]
- tests/test_date_formats.py#DateFormatsTests.test_masks_insert_locale_separators [tests/test_date_formats.py:L20-L26] --calls (inferred)--> src/archivia/date_formats.py#date_input_mask [src/archivia/date_formats.py:L20-L24]
- tests/test_date_formats.py#DateFormatsTests.test_parse_formats_into_same_iso_day [tests/test_date_formats.py:L9-L18] --calls (inferred)--> src/archivia/date_formats.py#display_date [src/archivia/date_formats.py:L56-L61]
- tests/test_date_formats.py#DateFormatsTests.test_parse_formats_into_same_iso_day [tests/test_date_formats.py:L9-L18] --calls (inferred)--> src/archivia/date_formats.py#parse_user_date [src/archivia/date_formats.py:L36-L53]

## Relações de entrada

- tests/test_date_formats.py [tests/test_date_formats.py:L1-L64] --contains (extracted)--> tests/test_date_formats.py#DateFormatsTests [tests/test_date_formats.py:L8-L59]
- tests/test_date_formats.py#DateFormatsTests [tests/test_date_formats.py:L8-L59] --contains (extracted)--> tests/test_date_formats.py#DateFormatsTests.test_display_timestamp_in_utc [tests/test_date_formats.py:L40-L44]
- tests/test_date_formats.py#DateFormatsTests [tests/test_date_formats.py:L8-L59] --contains (extracted)--> tests/test_date_formats.py#DateFormatsTests.test_empty_date_and_reject_invalid_or_ambiguous [tests/test_date_formats.py:L46-L59]
- tests/test_date_formats.py#DateFormatsTests [tests/test_date_formats.py:L8-L59] --contains (extracted)--> tests/test_date_formats.py#DateFormatsTests.test_masked_blank_fields_and_incomplete_dates [tests/test_date_formats.py:L28-L38]
- tests/test_date_formats.py#DateFormatsTests [tests/test_date_formats.py:L8-L59] --contains (extracted)--> tests/test_date_formats.py#DateFormatsTests.test_masks_insert_locale_separators [tests/test_date_formats.py:L20-L26]
- tests/test_date_formats.py#DateFormatsTests [tests/test_date_formats.py:L8-L59] --contains (extracted)--> tests/test_date_formats.py#DateFormatsTests.test_parse_formats_into_same_iso_day [tests/test_date_formats.py:L9-L18]
