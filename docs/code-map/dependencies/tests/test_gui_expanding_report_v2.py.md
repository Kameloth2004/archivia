# tests/test_gui_expanding_report_v2.py

## Símbolos

- tests/test_gui_expanding_report_v2.py [tests/test_gui_expanding_report_v2.py:L1-L89]
- tests/test_gui_expanding_report_v2.py#ExpandingReportTests [tests/test_gui_expanding_report_v2.py:L19-L84]
- tests/test_gui_expanding_report_v2.py#ExpandingReportTests.setUpClass [tests/test_gui_expanding_report_v2.py:L21-L22]
- tests/test_gui_expanding_report_v2.py#ExpandingReportTests.test_height_grows_to_fit_full_report [tests/test_gui_expanding_report_v2.py:L37-L46]
- tests/test_gui_expanding_report_v2.py#ExpandingReportTests.test_home_report_stays_collapsible_and_external_scroll_exists [tests/test_gui_expanding_report_v2.py:L72-L84]
- tests/test_gui_expanding_report_v2.py#ExpandingReportTests.test_readonly_and_no_internal_scrollbar [tests/test_gui_expanding_report_v2.py:L24-L35]
- tests/test_gui_expanding_report_v2.py#ExpandingReportTests.test_report_recalculates_after_text_and_width_change [tests/test_gui_expanding_report_v2.py:L48-L70]

## Relações de saída

- tests/test_gui_expanding_report_v2.py [tests/test_gui_expanding_report_v2.py:L1-L89] --contains (extracted)--> tests/test_gui_expanding_report_v2.py#ExpandingReportTests [tests/test_gui_expanding_report_v2.py:L19-L84]
- tests/test_gui_expanding_report_v2.py [tests/test_gui_expanding_report_v2.py:L1-L89] --imports (extracted)--> PySide6.QtCore [referência não resolvida]
- tests/test_gui_expanding_report_v2.py [tests/test_gui_expanding_report_v2.py:L1-L89] --imports (extracted)--> PySide6.QtWidgets [referência não resolvida]
- tests/test_gui_expanding_report_v2.py [tests/test_gui_expanding_report_v2.py:L1-L89] --imports (extracted)--> archivia.gui [referência não resolvida]
- tests/test_gui_expanding_report_v2.py [tests/test_gui_expanding_report_v2.py:L1-L89] --imports (extracted)--> archivia.gui_expanding_report [referência não resolvida]
- tests/test_gui_expanding_report_v2.py [tests/test_gui_expanding_report_v2.py:L1-L89] --imports (extracted)--> os [referência não resolvida]
- tests/test_gui_expanding_report_v2.py [tests/test_gui_expanding_report_v2.py:L1-L89] --imports (extracted)--> unittest [referência não resolvida]
- tests/test_gui_expanding_report_v2.py#ExpandingReportTests [tests/test_gui_expanding_report_v2.py:L19-L84] --contains (extracted)--> tests/test_gui_expanding_report_v2.py#ExpandingReportTests.setUpClass [tests/test_gui_expanding_report_v2.py:L21-L22]
- tests/test_gui_expanding_report_v2.py#ExpandingReportTests [tests/test_gui_expanding_report_v2.py:L19-L84] --contains (extracted)--> tests/test_gui_expanding_report_v2.py#ExpandingReportTests.test_height_grows_to_fit_full_report [tests/test_gui_expanding_report_v2.py:L37-L46]
- tests/test_gui_expanding_report_v2.py#ExpandingReportTests [tests/test_gui_expanding_report_v2.py:L19-L84] --contains (extracted)--> tests/test_gui_expanding_report_v2.py#ExpandingReportTests.test_home_report_stays_collapsible_and_external_scroll_exists [tests/test_gui_expanding_report_v2.py:L72-L84]
- tests/test_gui_expanding_report_v2.py#ExpandingReportTests [tests/test_gui_expanding_report_v2.py:L19-L84] --contains (extracted)--> tests/test_gui_expanding_report_v2.py#ExpandingReportTests.test_readonly_and_no_internal_scrollbar [tests/test_gui_expanding_report_v2.py:L24-L35]
- tests/test_gui_expanding_report_v2.py#ExpandingReportTests [tests/test_gui_expanding_report_v2.py:L19-L84] --contains (extracted)--> tests/test_gui_expanding_report_v2.py#ExpandingReportTests.test_report_recalculates_after_text_and_width_change [tests/test_gui_expanding_report_v2.py:L48-L70]
- tests/test_gui_expanding_report_v2.py#ExpandingReportTests.test_height_grows_to_fit_full_report [tests/test_gui_expanding_report_v2.py:L37-L46] --calls (inferred)--> src/archivia/gui_expanding_report.py#ExpandingReport [src/archivia/gui_expanding_report.py:L17-L65]
- tests/test_gui_expanding_report_v2.py#ExpandingReportTests.test_home_report_stays_collapsible_and_external_scroll_exists [tests/test_gui_expanding_report_v2.py:L72-L84] --calls (inferred)--> src/archivia/gui.py#ArchivIAWindow [src/archivia/gui.py:L53-L2685]
- tests/test_gui_expanding_report_v2.py#ExpandingReportTests.test_readonly_and_no_internal_scrollbar [tests/test_gui_expanding_report_v2.py:L24-L35] --calls (inferred)--> src/archivia/gui_expanding_report.py#ExpandingReport [src/archivia/gui_expanding_report.py:L17-L65]
- tests/test_gui_expanding_report_v2.py#ExpandingReportTests.test_report_recalculates_after_text_and_width_change [tests/test_gui_expanding_report_v2.py:L48-L70] --calls (inferred)--> src/archivia/gui_expanding_report.py#ExpandingReport [src/archivia/gui_expanding_report.py:L17-L65]

## Relações de entrada

- tests/test_gui_expanding_report_v2.py [tests/test_gui_expanding_report_v2.py:L1-L89] --contains (extracted)--> tests/test_gui_expanding_report_v2.py#ExpandingReportTests [tests/test_gui_expanding_report_v2.py:L19-L84]
- tests/test_gui_expanding_report_v2.py#ExpandingReportTests [tests/test_gui_expanding_report_v2.py:L19-L84] --contains (extracted)--> tests/test_gui_expanding_report_v2.py#ExpandingReportTests.setUpClass [tests/test_gui_expanding_report_v2.py:L21-L22]
- tests/test_gui_expanding_report_v2.py#ExpandingReportTests [tests/test_gui_expanding_report_v2.py:L19-L84] --contains (extracted)--> tests/test_gui_expanding_report_v2.py#ExpandingReportTests.test_height_grows_to_fit_full_report [tests/test_gui_expanding_report_v2.py:L37-L46]
- tests/test_gui_expanding_report_v2.py#ExpandingReportTests [tests/test_gui_expanding_report_v2.py:L19-L84] --contains (extracted)--> tests/test_gui_expanding_report_v2.py#ExpandingReportTests.test_home_report_stays_collapsible_and_external_scroll_exists [tests/test_gui_expanding_report_v2.py:L72-L84]
- tests/test_gui_expanding_report_v2.py#ExpandingReportTests [tests/test_gui_expanding_report_v2.py:L19-L84] --contains (extracted)--> tests/test_gui_expanding_report_v2.py#ExpandingReportTests.test_readonly_and_no_internal_scrollbar [tests/test_gui_expanding_report_v2.py:L24-L35]
- tests/test_gui_expanding_report_v2.py#ExpandingReportTests [tests/test_gui_expanding_report_v2.py:L19-L84] --contains (extracted)--> tests/test_gui_expanding_report_v2.py#ExpandingReportTests.test_report_recalculates_after_text_and_width_change [tests/test_gui_expanding_report_v2.py:L48-L70]
