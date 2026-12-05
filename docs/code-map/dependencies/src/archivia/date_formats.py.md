# src/archivia/date_formats.py

## Símbolos

- src/archivia/date_formats.py [src/archivia/date_formats.py:L1-L72]
- src/archivia/date_formats.py#date_input_mask [src/archivia/date_formats.py:L20-L24]
- src/archivia/date_formats.py#display_date [src/archivia/date_formats.py:L56-L61]
- src/archivia/date_formats.py#display_timestamp [src/archivia/date_formats.py:L64-L71]
- src/archivia/date_formats.py#is_empty_date_field [src/archivia/date_formats.py:L27-L33]
- src/archivia/date_formats.py#parse_user_date [src/archivia/date_formats.py:L36-L53]

## Relações de saída

- src/archivia/date_formats.py [src/archivia/date_formats.py:L1-L72] --contains (extracted)--> src/archivia/date_formats.py#date_input_mask [src/archivia/date_formats.py:L20-L24]
- src/archivia/date_formats.py [src/archivia/date_formats.py:L1-L72] --contains (extracted)--> src/archivia/date_formats.py#display_date [src/archivia/date_formats.py:L56-L61]
- src/archivia/date_formats.py [src/archivia/date_formats.py:L1-L72] --contains (extracted)--> src/archivia/date_formats.py#display_timestamp [src/archivia/date_formats.py:L64-L71]
- src/archivia/date_formats.py [src/archivia/date_formats.py:L1-L72] --contains (extracted)--> src/archivia/date_formats.py#is_empty_date_field [src/archivia/date_formats.py:L27-L33]
- src/archivia/date_formats.py [src/archivia/date_formats.py:L1-L72] --contains (extracted)--> src/archivia/date_formats.py#parse_user_date [src/archivia/date_formats.py:L36-L53]
- src/archivia/date_formats.py [src/archivia/date_formats.py:L1-L72] --imports (extracted)--> datetime [referência não resolvida]
- src/archivia/date_formats.py#parse_user_date [src/archivia/date_formats.py:L36-L53] --calls (extracted)--> src/archivia/date_formats.py#is_empty_date_field [src/archivia/date_formats.py:L27-L33]

## Relações de entrada

- src/archivia/date_formats.py [src/archivia/date_formats.py:L1-L72] --contains (extracted)--> src/archivia/date_formats.py#date_input_mask [src/archivia/date_formats.py:L20-L24]
- src/archivia/date_formats.py [src/archivia/date_formats.py:L1-L72] --contains (extracted)--> src/archivia/date_formats.py#display_date [src/archivia/date_formats.py:L56-L61]
- src/archivia/date_formats.py [src/archivia/date_formats.py:L1-L72] --contains (extracted)--> src/archivia/date_formats.py#display_timestamp [src/archivia/date_formats.py:L64-L71]
- src/archivia/date_formats.py [src/archivia/date_formats.py:L1-L72] --contains (extracted)--> src/archivia/date_formats.py#is_empty_date_field [src/archivia/date_formats.py:L27-L33]
- src/archivia/date_formats.py [src/archivia/date_formats.py:L1-L72] --contains (extracted)--> src/archivia/date_formats.py#parse_user_date [src/archivia/date_formats.py:L36-L53]
- src/archivia/date_formats.py#parse_user_date [src/archivia/date_formats.py:L36-L53] --calls (extracted)--> src/archivia/date_formats.py#is_empty_date_field [src/archivia/date_formats.py:L27-L33]
- src/archivia/gui.py#ArchivIAWindow._change_date_format [src/archivia/gui.py:L1074-L1112] --calls (inferred)--> src/archivia/date_formats.py#display_timestamp [src/archivia/date_formats.py:L64-L71]
- src/archivia/gui.py#ArchivIAWindow._change_date_format [src/archivia/gui.py:L1074-L1112] --calls (inferred)--> src/archivia/date_formats.py#parse_user_date [src/archivia/date_formats.py:L36-L53]
- src/archivia/gui_date_field.py#CalendarDateEdit.__init__ [src/archivia/gui_date_field.py:L18-L44] --calls (inferred)--> src/archivia/date_formats.py#date_input_mask [src/archivia/date_formats.py:L20-L24]
- src/archivia/gui_date_field.py#CalendarDateEdit._date_chosen [src/archivia/gui_date_field.py:L73-L79] --calls (inferred)--> src/archivia/date_formats.py#display_date [src/archivia/date_formats.py:L56-L61]
- src/archivia/gui_date_field.py#CalendarDateEdit._show_calendar [src/archivia/gui_date_field.py:L61-L71] --calls (inferred)--> src/archivia/date_formats.py#parse_user_date [src/archivia/date_formats.py:L36-L53]
- src/archivia/gui_date_field.py#CalendarDateEdit.set_date_format [src/archivia/gui_date_field.py:L46-L59] --calls (inferred)--> src/archivia/date_formats.py#date_input_mask [src/archivia/date_formats.py:L20-L24]
- src/archivia/gui_date_field.py#CalendarDateEdit.set_date_format [src/archivia/gui_date_field.py:L46-L59] --calls (inferred)--> src/archivia/date_formats.py#display_date [src/archivia/date_formats.py:L56-L61]
- src/archivia/gui_date_field.py#CalendarDateEdit.set_date_format [src/archivia/gui_date_field.py:L46-L59] --calls (inferred)--> src/archivia/date_formats.py#parse_user_date [src/archivia/date_formats.py:L36-L53]
- src/archivia/gui_date_picker.py#CalendarDateEdit._select_date [src/archivia/gui_date_picker.py:L94-L101] --calls (inferred)--> src/archivia/date_formats.py#display_date [src/archivia/date_formats.py:L56-L61]
- src/archivia/gui_date_picker.py#CalendarDateEdit._show_calendar [src/archivia/gui_date_picker.py:L75-L92] --calls (inferred)--> src/archivia/date_formats.py#parse_user_date [src/archivia/date_formats.py:L36-L53]
- src/archivia/gui_date_picker.py#CalendarDateEdit.set_date_format [src/archivia/gui_date_picker.py:L67-L73] --calls (inferred)--> src/archivia/date_formats.py#date_input_mask [src/archivia/date_formats.py:L20-L24]
- src/archivia/gui_presentation.py#catalog_filters [src/archivia/gui_presentation.py:L14-L29] --calls (inferred)--> src/archivia/date_formats.py#parse_user_date [src/archivia/date_formats.py:L36-L53]
- src/archivia/table_rows.py#catalog_rows [src/archivia/table_rows.py:L56-L67] --calls (inferred)--> src/archivia/date_formats.py#display_timestamp [src/archivia/date_formats.py:L64-L71]
- tests/test_date_formats.py#DateFormatsTests.test_display_timestamp_in_utc [tests/test_date_formats.py:L40-L44] --calls (inferred)--> src/archivia/date_formats.py#display_timestamp [src/archivia/date_formats.py:L64-L71]
- tests/test_date_formats.py#DateFormatsTests.test_empty_date_and_reject_invalid_or_ambiguous [tests/test_date_formats.py:L46-L59] --calls (inferred)--> src/archivia/date_formats.py#parse_user_date [src/archivia/date_formats.py:L36-L53]
- tests/test_date_formats.py#DateFormatsTests.test_masked_blank_fields_and_incomplete_dates [tests/test_date_formats.py:L28-L38] --calls (inferred)--> src/archivia/date_formats.py#is_empty_date_field [src/archivia/date_formats.py:L27-L33]
- tests/test_date_formats.py#DateFormatsTests.test_masked_blank_fields_and_incomplete_dates [tests/test_date_formats.py:L28-L38] --calls (inferred)--> src/archivia/date_formats.py#parse_user_date [src/archivia/date_formats.py:L36-L53]
- tests/test_date_formats.py#DateFormatsTests.test_masks_insert_locale_separators [tests/test_date_formats.py:L20-L26] --calls (inferred)--> src/archivia/date_formats.py#date_input_mask [src/archivia/date_formats.py:L20-L24]
- tests/test_date_formats.py#DateFormatsTests.test_parse_formats_into_same_iso_day [tests/test_date_formats.py:L9-L18] --calls (inferred)--> src/archivia/date_formats.py#display_date [src/archivia/date_formats.py:L56-L61]
- tests/test_date_formats.py#DateFormatsTests.test_parse_formats_into_same_iso_day [tests/test_date_formats.py:L9-L18] --calls (inferred)--> src/archivia/date_formats.py#parse_user_date [src/archivia/date_formats.py:L36-L53]
