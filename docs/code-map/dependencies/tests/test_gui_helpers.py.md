# tests/test_gui_helpers.py

## Símbolos

- tests/test_gui_helpers.py [tests/test_gui_helpers.py:L1-L52]
- tests/test_gui_helpers.py#GUIHelpersTests [tests/test_gui_helpers.py:L7-L51]
- tests/test_gui_helpers.py#GUIHelpersTests.test_accepts_minimal_valid_date_plan_and_history [tests/test_gui_helpers.py:L42-L51]
- tests/test_gui_helpers.py#GUIHelpersTests.test_catalog_page_requires_iso_field_in_every_file [tests/test_gui_helpers.py:L26-L32]
- tests/test_gui_helpers.py#GUIHelpersTests.test_preview_requires_nested_summary [tests/test_gui_helpers.py:L19-L24]
- tests/test_gui_helpers.py#GUIHelpersTests.test_rejects_unknown_mode_and_wrong_shape [tests/test_gui_helpers.py:L34-L40]
- tests/test_gui_helpers.py#GUIHelpersTests.test_summary_empty_snapshot_is_valid [tests/test_gui_helpers.py:L8-L9]
- tests/test_gui_helpers.py#GUIHelpersTests.test_summary_requires_all_counts_if_catalog_exists [tests/test_gui_helpers.py:L11-L17]

## Relações de saída

- tests/test_gui_helpers.py [tests/test_gui_helpers.py:L1-L52] --contains (extracted)--> tests/test_gui_helpers.py#GUIHelpersTests [tests/test_gui_helpers.py:L7-L51]
- tests/test_gui_helpers.py [tests/test_gui_helpers.py:L1-L52] --imports (extracted)--> archivia.gui_helpers [referência não resolvida]
- tests/test_gui_helpers.py [tests/test_gui_helpers.py:L1-L52] --imports (extracted)--> unittest [referência não resolvida]
- tests/test_gui_helpers.py#GUIHelpersTests [tests/test_gui_helpers.py:L7-L51] --contains (extracted)--> tests/test_gui_helpers.py#GUIHelpersTests.test_accepts_minimal_valid_date_plan_and_history [tests/test_gui_helpers.py:L42-L51]
- tests/test_gui_helpers.py#GUIHelpersTests [tests/test_gui_helpers.py:L7-L51] --contains (extracted)--> tests/test_gui_helpers.py#GUIHelpersTests.test_catalog_page_requires_iso_field_in_every_file [tests/test_gui_helpers.py:L26-L32]
- tests/test_gui_helpers.py#GUIHelpersTests [tests/test_gui_helpers.py:L7-L51] --contains (extracted)--> tests/test_gui_helpers.py#GUIHelpersTests.test_preview_requires_nested_summary [tests/test_gui_helpers.py:L19-L24]
- tests/test_gui_helpers.py#GUIHelpersTests [tests/test_gui_helpers.py:L7-L51] --contains (extracted)--> tests/test_gui_helpers.py#GUIHelpersTests.test_rejects_unknown_mode_and_wrong_shape [tests/test_gui_helpers.py:L34-L40]
- tests/test_gui_helpers.py#GUIHelpersTests [tests/test_gui_helpers.py:L7-L51] --contains (extracted)--> tests/test_gui_helpers.py#GUIHelpersTests.test_summary_empty_snapshot_is_valid [tests/test_gui_helpers.py:L8-L9]
- tests/test_gui_helpers.py#GUIHelpersTests [tests/test_gui_helpers.py:L7-L51] --contains (extracted)--> tests/test_gui_helpers.py#GUIHelpersTests.test_summary_requires_all_counts_if_catalog_exists [tests/test_gui_helpers.py:L11-L17]
- tests/test_gui_helpers.py#GUIHelpersTests.test_accepts_minimal_valid_date_plan_and_history [tests/test_gui_helpers.py:L42-L51] --calls (inferred)--> src/archivia/gui_helpers.py#validate_gui_result [src/archivia/gui_helpers.py:L36-L69]
- tests/test_gui_helpers.py#GUIHelpersTests.test_catalog_page_requires_iso_field_in_every_file [tests/test_gui_helpers.py:L26-L32] --calls (inferred)--> src/archivia/gui_helpers.py#validate_gui_result [src/archivia/gui_helpers.py:L36-L69]
- tests/test_gui_helpers.py#GUIHelpersTests.test_preview_requires_nested_summary [tests/test_gui_helpers.py:L19-L24] --calls (inferred)--> src/archivia/gui_helpers.py#validate_gui_result [src/archivia/gui_helpers.py:L36-L69]
- tests/test_gui_helpers.py#GUIHelpersTests.test_rejects_unknown_mode_and_wrong_shape [tests/test_gui_helpers.py:L34-L40] --calls (inferred)--> src/archivia/gui_helpers.py#validate_gui_result [src/archivia/gui_helpers.py:L36-L69]
- tests/test_gui_helpers.py#GUIHelpersTests.test_summary_empty_snapshot_is_valid [tests/test_gui_helpers.py:L8-L9] --calls (inferred)--> src/archivia/gui_helpers.py#validate_gui_result [src/archivia/gui_helpers.py:L36-L69]
- tests/test_gui_helpers.py#GUIHelpersTests.test_summary_requires_all_counts_if_catalog_exists [tests/test_gui_helpers.py:L11-L17] --calls (inferred)--> src/archivia/gui_helpers.py#validate_gui_result [src/archivia/gui_helpers.py:L36-L69]

## Relações de entrada

- tests/test_gui_helpers.py [tests/test_gui_helpers.py:L1-L52] --contains (extracted)--> tests/test_gui_helpers.py#GUIHelpersTests [tests/test_gui_helpers.py:L7-L51]
- tests/test_gui_helpers.py#GUIHelpersTests [tests/test_gui_helpers.py:L7-L51] --contains (extracted)--> tests/test_gui_helpers.py#GUIHelpersTests.test_accepts_minimal_valid_date_plan_and_history [tests/test_gui_helpers.py:L42-L51]
- tests/test_gui_helpers.py#GUIHelpersTests [tests/test_gui_helpers.py:L7-L51] --contains (extracted)--> tests/test_gui_helpers.py#GUIHelpersTests.test_catalog_page_requires_iso_field_in_every_file [tests/test_gui_helpers.py:L26-L32]
- tests/test_gui_helpers.py#GUIHelpersTests [tests/test_gui_helpers.py:L7-L51] --contains (extracted)--> tests/test_gui_helpers.py#GUIHelpersTests.test_preview_requires_nested_summary [tests/test_gui_helpers.py:L19-L24]
- tests/test_gui_helpers.py#GUIHelpersTests [tests/test_gui_helpers.py:L7-L51] --contains (extracted)--> tests/test_gui_helpers.py#GUIHelpersTests.test_rejects_unknown_mode_and_wrong_shape [tests/test_gui_helpers.py:L34-L40]
- tests/test_gui_helpers.py#GUIHelpersTests [tests/test_gui_helpers.py:L7-L51] --contains (extracted)--> tests/test_gui_helpers.py#GUIHelpersTests.test_summary_empty_snapshot_is_valid [tests/test_gui_helpers.py:L8-L9]
- tests/test_gui_helpers.py#GUIHelpersTests [tests/test_gui_helpers.py:L7-L51] --contains (extracted)--> tests/test_gui_helpers.py#GUIHelpersTests.test_summary_requires_all_counts_if_catalog_exists [tests/test_gui_helpers.py:L11-L17]
