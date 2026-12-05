# tests/test_table_rows.py

## Símbolos

- tests/test_table_rows.py [tests/test_table_rows.py:L1-L70]
- tests/test_table_rows.py#TableRowsTests [tests/test_table_rows.py:L10-L69]
- tests/test_table_rows.py#TableRowsTests.test_catalog_rows_keep_iso_original_for_date_toggle [tests/test_table_rows.py:L50-L62]
- tests/test_table_rows.py#TableRowsTests.test_date_plan_rows_preserve_reason_and_warning [tests/test_table_rows.py:L34-L41]
- tests/test_table_rows.py#TableRowsTests.test_date_plan_rows_show_future_subfolder [tests/test_table_rows.py:L43-L48]
- tests/test_table_rows.py#TableRowsTests.test_duplicate_rows_repeat_original_tooltips [tests/test_table_rows.py:L25-L32]
- tests/test_table_rows.py#TableRowsTests.test_empty_tables [tests/test_table_rows.py:L64-L69]
- tests/test_table_rows.py#TableRowsTests.test_inventory_rows_are_immutable_presentations [tests/test_table_rows.py:L11-L18]
- tests/test_table_rows.py#TableRowsTests.test_origin_rows [tests/test_table_rows.py:L20-L23]

## Relações de saída

- tests/test_table_rows.py [tests/test_table_rows.py:L1-L70] --contains (extracted)--> tests/test_table_rows.py#TableRowsTests [tests/test_table_rows.py:L10-L69]
- tests/test_table_rows.py [tests/test_table_rows.py:L1-L70] --imports (extracted)--> archivia.table_rows [referência não resolvida]
- tests/test_table_rows.py [tests/test_table_rows.py:L1-L70] --imports (extracted)--> unittest [referência não resolvida]
- tests/test_table_rows.py#TableRowsTests [tests/test_table_rows.py:L10-L69] --contains (extracted)--> tests/test_table_rows.py#TableRowsTests.test_catalog_rows_keep_iso_original_for_date_toggle [tests/test_table_rows.py:L50-L62]
- tests/test_table_rows.py#TableRowsTests [tests/test_table_rows.py:L10-L69] --contains (extracted)--> tests/test_table_rows.py#TableRowsTests.test_date_plan_rows_preserve_reason_and_warning [tests/test_table_rows.py:L34-L41]
- tests/test_table_rows.py#TableRowsTests [tests/test_table_rows.py:L10-L69] --contains (extracted)--> tests/test_table_rows.py#TableRowsTests.test_date_plan_rows_show_future_subfolder [tests/test_table_rows.py:L43-L48]
- tests/test_table_rows.py#TableRowsTests [tests/test_table_rows.py:L10-L69] --contains (extracted)--> tests/test_table_rows.py#TableRowsTests.test_duplicate_rows_repeat_original_tooltips [tests/test_table_rows.py:L25-L32]
- tests/test_table_rows.py#TableRowsTests [tests/test_table_rows.py:L10-L69] --contains (extracted)--> tests/test_table_rows.py#TableRowsTests.test_empty_tables [tests/test_table_rows.py:L64-L69]
- tests/test_table_rows.py#TableRowsTests [tests/test_table_rows.py:L10-L69] --contains (extracted)--> tests/test_table_rows.py#TableRowsTests.test_inventory_rows_are_immutable_presentations [tests/test_table_rows.py:L11-L18]
- tests/test_table_rows.py#TableRowsTests [tests/test_table_rows.py:L10-L69] --contains (extracted)--> tests/test_table_rows.py#TableRowsTests.test_origin_rows [tests/test_table_rows.py:L20-L23]
- tests/test_table_rows.py#TableRowsTests.test_catalog_rows_keep_iso_original_for_date_toggle [tests/test_table_rows.py:L50-L62] --calls (inferred)--> src/archivia/table_rows.py#catalog_rows [src/archivia/table_rows.py:L56-L67]
- tests/test_table_rows.py#TableRowsTests.test_date_plan_rows_preserve_reason_and_warning [tests/test_table_rows.py:L34-L41] --calls (inferred)--> src/archivia/table_rows.py#date_plan_rows [src/archivia/table_rows.py:L39-L53]
- tests/test_table_rows.py#TableRowsTests.test_date_plan_rows_show_future_subfolder [tests/test_table_rows.py:L43-L48] --calls (inferred)--> src/archivia/table_rows.py#date_plan_rows [src/archivia/table_rows.py:L39-L53]
- tests/test_table_rows.py#TableRowsTests.test_duplicate_rows_repeat_original_tooltips [tests/test_table_rows.py:L25-L32] --calls (inferred)--> src/archivia/table_rows.py#duplicate_rows [src/archivia/table_rows.py:L28-L36]
- tests/test_table_rows.py#TableRowsTests.test_empty_tables [tests/test_table_rows.py:L64-L69] --calls (inferred)--> src/archivia/table_rows.py#catalog_rows [src/archivia/table_rows.py:L56-L67]
- tests/test_table_rows.py#TableRowsTests.test_empty_tables [tests/test_table_rows.py:L64-L69] --calls (inferred)--> src/archivia/table_rows.py#date_plan_rows [src/archivia/table_rows.py:L39-L53]
- tests/test_table_rows.py#TableRowsTests.test_empty_tables [tests/test_table_rows.py:L64-L69] --calls (inferred)--> src/archivia/table_rows.py#duplicate_rows [src/archivia/table_rows.py:L28-L36]
- tests/test_table_rows.py#TableRowsTests.test_empty_tables [tests/test_table_rows.py:L64-L69] --calls (inferred)--> src/archivia/table_rows.py#inventory_preview_rows [src/archivia/table_rows.py:L13-L17]
- tests/test_table_rows.py#TableRowsTests.test_empty_tables [tests/test_table_rows.py:L64-L69] --calls (inferred)--> src/archivia/table_rows.py#origin_rows [src/archivia/table_rows.py:L20-L25]
- tests/test_table_rows.py#TableRowsTests.test_inventory_rows_are_immutable_presentations [tests/test_table_rows.py:L11-L18] --calls (inferred)--> src/archivia/table_rows.py#inventory_preview_rows [src/archivia/table_rows.py:L13-L17]
- tests/test_table_rows.py#TableRowsTests.test_origin_rows [tests/test_table_rows.py:L20-L23] --calls (inferred)--> src/archivia/table_rows.py#origin_rows [src/archivia/table_rows.py:L20-L25]

## Relações de entrada

- tests/test_table_rows.py [tests/test_table_rows.py:L1-L70] --contains (extracted)--> tests/test_table_rows.py#TableRowsTests [tests/test_table_rows.py:L10-L69]
- tests/test_table_rows.py#TableRowsTests [tests/test_table_rows.py:L10-L69] --contains (extracted)--> tests/test_table_rows.py#TableRowsTests.test_catalog_rows_keep_iso_original_for_date_toggle [tests/test_table_rows.py:L50-L62]
- tests/test_table_rows.py#TableRowsTests [tests/test_table_rows.py:L10-L69] --contains (extracted)--> tests/test_table_rows.py#TableRowsTests.test_date_plan_rows_preserve_reason_and_warning [tests/test_table_rows.py:L34-L41]
- tests/test_table_rows.py#TableRowsTests [tests/test_table_rows.py:L10-L69] --contains (extracted)--> tests/test_table_rows.py#TableRowsTests.test_date_plan_rows_show_future_subfolder [tests/test_table_rows.py:L43-L48]
- tests/test_table_rows.py#TableRowsTests [tests/test_table_rows.py:L10-L69] --contains (extracted)--> tests/test_table_rows.py#TableRowsTests.test_duplicate_rows_repeat_original_tooltips [tests/test_table_rows.py:L25-L32]
- tests/test_table_rows.py#TableRowsTests [tests/test_table_rows.py:L10-L69] --contains (extracted)--> tests/test_table_rows.py#TableRowsTests.test_empty_tables [tests/test_table_rows.py:L64-L69]
- tests/test_table_rows.py#TableRowsTests [tests/test_table_rows.py:L10-L69] --contains (extracted)--> tests/test_table_rows.py#TableRowsTests.test_inventory_rows_are_immutable_presentations [tests/test_table_rows.py:L11-L18]
- tests/test_table_rows.py#TableRowsTests [tests/test_table_rows.py:L10-L69] --contains (extracted)--> tests/test_table_rows.py#TableRowsTests.test_origin_rows [tests/test_table_rows.py:L20-L23]
