# tests/test_home_catalog.py

## Símbolos

- tests/test_home_catalog.py [tests/test_home_catalog.py:L1-L41]
- tests/test_home_catalog.py#HomeCatalogEligibilityTests [tests/test_home_catalog.py:L7-L40]
- tests/test_home_catalog.py#HomeCatalogEligibilityTests.test_allows_complete_preview_for_selected_folder [tests/test_home_catalog.py:L8-L10]
- tests/test_home_catalog.py#HomeCatalogEligibilityTests.test_denies_changed_source_and_empty_selection [tests/test_home_catalog.py:L25-L28]
- tests/test_home_catalog.py#HomeCatalogEligibilityTests.test_denies_malformed_counts_and_errors [tests/test_home_catalog.py:L30-L40]
- tests/test_home_catalog.py#HomeCatalogEligibilityTests.test_denies_missing_or_incomplete_preview [tests/test_home_catalog.py:L12-L17]
- tests/test_home_catalog.py#HomeCatalogEligibilityTests.test_denies_preview_with_errors [tests/test_home_catalog.py:L19-L23]

## Relações de saída

- tests/test_home_catalog.py [tests/test_home_catalog.py:L1-L41] --contains (extracted)--> tests/test_home_catalog.py#HomeCatalogEligibilityTests [tests/test_home_catalog.py:L7-L40]
- tests/test_home_catalog.py [tests/test_home_catalog.py:L1-L41] --imports (extracted)--> archivia.gui_helpers [referência não resolvida]
- tests/test_home_catalog.py [tests/test_home_catalog.py:L1-L41] --imports (extracted)--> unittest [referência não resolvida]
- tests/test_home_catalog.py#HomeCatalogEligibilityTests [tests/test_home_catalog.py:L7-L40] --contains (extracted)--> tests/test_home_catalog.py#HomeCatalogEligibilityTests.test_allows_complete_preview_for_selected_folder [tests/test_home_catalog.py:L8-L10]
- tests/test_home_catalog.py#HomeCatalogEligibilityTests [tests/test_home_catalog.py:L7-L40] --contains (extracted)--> tests/test_home_catalog.py#HomeCatalogEligibilityTests.test_denies_changed_source_and_empty_selection [tests/test_home_catalog.py:L25-L28]
- tests/test_home_catalog.py#HomeCatalogEligibilityTests [tests/test_home_catalog.py:L7-L40] --contains (extracted)--> tests/test_home_catalog.py#HomeCatalogEligibilityTests.test_denies_malformed_counts_and_errors [tests/test_home_catalog.py:L30-L40]
- tests/test_home_catalog.py#HomeCatalogEligibilityTests [tests/test_home_catalog.py:L7-L40] --contains (extracted)--> tests/test_home_catalog.py#HomeCatalogEligibilityTests.test_denies_missing_or_incomplete_preview [tests/test_home_catalog.py:L12-L17]
- tests/test_home_catalog.py#HomeCatalogEligibilityTests [tests/test_home_catalog.py:L7-L40] --contains (extracted)--> tests/test_home_catalog.py#HomeCatalogEligibilityTests.test_denies_preview_with_errors [tests/test_home_catalog.py:L19-L23]
- tests/test_home_catalog.py#HomeCatalogEligibilityTests.test_allows_complete_preview_for_selected_folder [tests/test_home_catalog.py:L8-L10] --calls (inferred)--> src/archivia/gui_helpers.py#can_save_inventory_preview [src/archivia/gui_helpers.py:L87-L103]
- tests/test_home_catalog.py#HomeCatalogEligibilityTests.test_denies_changed_source_and_empty_selection [tests/test_home_catalog.py:L25-L28] --calls (inferred)--> src/archivia/gui_helpers.py#can_save_inventory_preview [src/archivia/gui_helpers.py:L87-L103]
- tests/test_home_catalog.py#HomeCatalogEligibilityTests.test_denies_malformed_counts_and_errors [tests/test_home_catalog.py:L30-L40] --calls (inferred)--> src/archivia/gui_helpers.py#can_save_inventory_preview [src/archivia/gui_helpers.py:L87-L103]
- tests/test_home_catalog.py#HomeCatalogEligibilityTests.test_denies_missing_or_incomplete_preview [tests/test_home_catalog.py:L12-L17] --calls (inferred)--> src/archivia/gui_helpers.py#can_save_inventory_preview [src/archivia/gui_helpers.py:L87-L103]
- tests/test_home_catalog.py#HomeCatalogEligibilityTests.test_denies_preview_with_errors [tests/test_home_catalog.py:L19-L23] --calls (inferred)--> src/archivia/gui_helpers.py#can_save_inventory_preview [src/archivia/gui_helpers.py:L87-L103]

## Relações de entrada

- tests/test_home_catalog.py [tests/test_home_catalog.py:L1-L41] --contains (extracted)--> tests/test_home_catalog.py#HomeCatalogEligibilityTests [tests/test_home_catalog.py:L7-L40]
- tests/test_home_catalog.py#HomeCatalogEligibilityTests [tests/test_home_catalog.py:L7-L40] --contains (extracted)--> tests/test_home_catalog.py#HomeCatalogEligibilityTests.test_allows_complete_preview_for_selected_folder [tests/test_home_catalog.py:L8-L10]
- tests/test_home_catalog.py#HomeCatalogEligibilityTests [tests/test_home_catalog.py:L7-L40] --contains (extracted)--> tests/test_home_catalog.py#HomeCatalogEligibilityTests.test_denies_changed_source_and_empty_selection [tests/test_home_catalog.py:L25-L28]
- tests/test_home_catalog.py#HomeCatalogEligibilityTests [tests/test_home_catalog.py:L7-L40] --contains (extracted)--> tests/test_home_catalog.py#HomeCatalogEligibilityTests.test_denies_malformed_counts_and_errors [tests/test_home_catalog.py:L30-L40]
- tests/test_home_catalog.py#HomeCatalogEligibilityTests [tests/test_home_catalog.py:L7-L40] --contains (extracted)--> tests/test_home_catalog.py#HomeCatalogEligibilityTests.test_denies_missing_or_incomplete_preview [tests/test_home_catalog.py:L12-L17]
- tests/test_home_catalog.py#HomeCatalogEligibilityTests [tests/test_home_catalog.py:L7-L40] --contains (extracted)--> tests/test_home_catalog.py#HomeCatalogEligibilityTests.test_denies_preview_with_errors [tests/test_home_catalog.py:L19-L23]
