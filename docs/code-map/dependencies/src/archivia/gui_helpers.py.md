# src/archivia/gui_helpers.py

## Símbolos

- src/archivia/gui_helpers.py [src/archivia/gui_helpers.py:L1-L104]
- src/archivia/gui_helpers.py#_require_mapping [src/archivia/gui_helpers.py:L72-L79]
- src/archivia/gui_helpers.py#_require_sequence [src/archivia/gui_helpers.py:L82-L84]
- src/archivia/gui_helpers.py#can_save_inventory_preview [src/archivia/gui_helpers.py:L87-L103]
- src/archivia/gui_helpers.py#validate_gui_result [src/archivia/gui_helpers.py:L36-L69]

## Relações de saída

- src/archivia/gui_helpers.py [src/archivia/gui_helpers.py:L1-L104] --contains (extracted)--> src/archivia/gui_helpers.py#_require_mapping [src/archivia/gui_helpers.py:L72-L79]
- src/archivia/gui_helpers.py [src/archivia/gui_helpers.py:L1-L104] --contains (extracted)--> src/archivia/gui_helpers.py#_require_sequence [src/archivia/gui_helpers.py:L82-L84]
- src/archivia/gui_helpers.py [src/archivia/gui_helpers.py:L1-L104] --contains (extracted)--> src/archivia/gui_helpers.py#can_save_inventory_preview [src/archivia/gui_helpers.py:L87-L103]
- src/archivia/gui_helpers.py [src/archivia/gui_helpers.py:L1-L104] --contains (extracted)--> src/archivia/gui_helpers.py#validate_gui_result [src/archivia/gui_helpers.py:L36-L69]
- src/archivia/gui_helpers.py [src/archivia/gui_helpers.py:L1-L104] --imports (extracted)--> typing [referência não resolvida]
- src/archivia/gui_helpers.py#validate_gui_result [src/archivia/gui_helpers.py:L36-L69] --calls (extracted)--> src/archivia/gui_helpers.py#_require_mapping [src/archivia/gui_helpers.py:L72-L79]
- src/archivia/gui_helpers.py#validate_gui_result [src/archivia/gui_helpers.py:L36-L69] --calls (extracted)--> src/archivia/gui_helpers.py#_require_sequence [src/archivia/gui_helpers.py:L82-L84]

## Relações de entrada

- src/archivia/gui.py#ArchivIAWindow._confirm_catalog_preview [src/archivia/gui.py:L1236-L1272] --calls (inferred)--> src/archivia/gui_helpers.py#can_save_inventory_preview [src/archivia/gui_helpers.py:L87-L103]
- src/archivia/gui.py#ArchivIAWindow._home_view_preview [src/archivia/gui.py:L1633-L1643] --calls (inferred)--> src/archivia/gui_helpers.py#can_save_inventory_preview [src/archivia/gui_helpers.py:L87-L103]
- src/archivia/gui.py#ArchivIAWindow._set_busy [src/archivia/gui.py:L2114-L2207] --calls (inferred)--> src/archivia/gui_helpers.py#can_save_inventory_preview [src/archivia/gui_helpers.py:L87-L103]
- src/archivia/gui.py#ArchivIAWindow._show_result [src/archivia/gui.py:L2209-L2219] --calls (inferred)--> src/archivia/gui_helpers.py#validate_gui_result [src/archivia/gui_helpers.py:L36-L69]
- src/archivia/gui_helpers.py [src/archivia/gui_helpers.py:L1-L104] --contains (extracted)--> src/archivia/gui_helpers.py#_require_mapping [src/archivia/gui_helpers.py:L72-L79]
- src/archivia/gui_helpers.py [src/archivia/gui_helpers.py:L1-L104] --contains (extracted)--> src/archivia/gui_helpers.py#_require_sequence [src/archivia/gui_helpers.py:L82-L84]
- src/archivia/gui_helpers.py [src/archivia/gui_helpers.py:L1-L104] --contains (extracted)--> src/archivia/gui_helpers.py#can_save_inventory_preview [src/archivia/gui_helpers.py:L87-L103]
- src/archivia/gui_helpers.py [src/archivia/gui_helpers.py:L1-L104] --contains (extracted)--> src/archivia/gui_helpers.py#validate_gui_result [src/archivia/gui_helpers.py:L36-L69]
- src/archivia/gui_helpers.py#validate_gui_result [src/archivia/gui_helpers.py:L36-L69] --calls (extracted)--> src/archivia/gui_helpers.py#_require_mapping [src/archivia/gui_helpers.py:L72-L79]
- src/archivia/gui_helpers.py#validate_gui_result [src/archivia/gui_helpers.py:L36-L69] --calls (extracted)--> src/archivia/gui_helpers.py#_require_sequence [src/archivia/gui_helpers.py:L82-L84]
- src/archivia/quick_library.py#QuickLibrary._load_page [src/archivia/quick_library.py:L171-L177] --calls (inferred)--> src/archivia/gui_helpers.py#validate_gui_result [src/archivia/gui_helpers.py:L36-L69]
- src/archivia/quick_library.py#QuickLibrary.ask.operation [src/archivia/quick_library.py:L208-L211] --calls (inferred)--> src/archivia/gui_helpers.py#validate_gui_result [src/archivia/gui_helpers.py:L36-L69]
- src/archivia/quick_library.py#QuickLibrary.examine.operation [src/archivia/quick_library.py:L138-L144] --calls (inferred)--> src/archivia/gui_helpers.py#validate_gui_result [src/archivia/gui_helpers.py:L36-L69]
- src/archivia/quick_library.py#QuickLibrary.loadHistory.operation [src/archivia/quick_library.py:L163-L168] --calls (inferred)--> src/archivia/gui_helpers.py#validate_gui_result [src/archivia/gui_helpers.py:L36-L69]
- tests/test_gui_helpers.py#GUIHelpersTests.test_accepts_minimal_valid_date_plan_and_history [tests/test_gui_helpers.py:L42-L51] --calls (inferred)--> src/archivia/gui_helpers.py#validate_gui_result [src/archivia/gui_helpers.py:L36-L69]
- tests/test_gui_helpers.py#GUIHelpersTests.test_catalog_page_requires_iso_field_in_every_file [tests/test_gui_helpers.py:L26-L32] --calls (inferred)--> src/archivia/gui_helpers.py#validate_gui_result [src/archivia/gui_helpers.py:L36-L69]
- tests/test_gui_helpers.py#GUIHelpersTests.test_preview_requires_nested_summary [tests/test_gui_helpers.py:L19-L24] --calls (inferred)--> src/archivia/gui_helpers.py#validate_gui_result [src/archivia/gui_helpers.py:L36-L69]
- tests/test_gui_helpers.py#GUIHelpersTests.test_rejects_unknown_mode_and_wrong_shape [tests/test_gui_helpers.py:L34-L40] --calls (inferred)--> src/archivia/gui_helpers.py#validate_gui_result [src/archivia/gui_helpers.py:L36-L69]
- tests/test_gui_helpers.py#GUIHelpersTests.test_summary_empty_snapshot_is_valid [tests/test_gui_helpers.py:L8-L9] --calls (inferred)--> src/archivia/gui_helpers.py#validate_gui_result [src/archivia/gui_helpers.py:L36-L69]
- tests/test_gui_helpers.py#GUIHelpersTests.test_summary_requires_all_counts_if_catalog_exists [tests/test_gui_helpers.py:L11-L17] --calls (inferred)--> src/archivia/gui_helpers.py#validate_gui_result [src/archivia/gui_helpers.py:L36-L69]
- tests/test_home_catalog.py#HomeCatalogEligibilityTests.test_allows_complete_preview_for_selected_folder [tests/test_home_catalog.py:L8-L10] --calls (inferred)--> src/archivia/gui_helpers.py#can_save_inventory_preview [src/archivia/gui_helpers.py:L87-L103]
- tests/test_home_catalog.py#HomeCatalogEligibilityTests.test_denies_changed_source_and_empty_selection [tests/test_home_catalog.py:L25-L28] --calls (inferred)--> src/archivia/gui_helpers.py#can_save_inventory_preview [src/archivia/gui_helpers.py:L87-L103]
- tests/test_home_catalog.py#HomeCatalogEligibilityTests.test_denies_malformed_counts_and_errors [tests/test_home_catalog.py:L30-L40] --calls (inferred)--> src/archivia/gui_helpers.py#can_save_inventory_preview [src/archivia/gui_helpers.py:L87-L103]
- tests/test_home_catalog.py#HomeCatalogEligibilityTests.test_denies_missing_or_incomplete_preview [tests/test_home_catalog.py:L12-L17] --calls (inferred)--> src/archivia/gui_helpers.py#can_save_inventory_preview [src/archivia/gui_helpers.py:L87-L103]
- tests/test_home_catalog.py#HomeCatalogEligibilityTests.test_denies_preview_with_errors [tests/test_home_catalog.py:L19-L23] --calls (inferred)--> src/archivia/gui_helpers.py#can_save_inventory_preview [src/archivia/gui_helpers.py:L87-L103]
