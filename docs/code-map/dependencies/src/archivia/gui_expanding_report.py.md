# src/archivia/gui_expanding_report.py

## Símbolos

- src/archivia/gui_expanding_report.py [src/archivia/gui_expanding_report.py:L1-L66]
- src/archivia/gui_expanding_report.py#ExpandingReport [src/archivia/gui_expanding_report.py:L17-L65]
- src/archivia/gui_expanding_report.py#ExpandingReport.__init__ [src/archivia/gui_expanding_report.py:L20-L29]
- src/archivia/gui_expanding_report.py#ExpandingReport._update_height [src/archivia/gui_expanding_report.py:L31-L55]
- src/archivia/gui_expanding_report.py#ExpandingReport.resizeEvent [src/archivia/gui_expanding_report.py:L61-L65]
- src/archivia/gui_expanding_report.py#ExpandingReport.showEvent [src/archivia/gui_expanding_report.py:L57-L59]

## Relações de saída

- src/archivia/gui_expanding_report.py [src/archivia/gui_expanding_report.py:L1-L66] --contains (extracted)--> src/archivia/gui_expanding_report.py#ExpandingReport [src/archivia/gui_expanding_report.py:L17-L65]
- src/archivia/gui_expanding_report.py [src/archivia/gui_expanding_report.py:L1-L66] --imports (extracted)--> PySide6.QtCore [referência não resolvida]
- src/archivia/gui_expanding_report.py [src/archivia/gui_expanding_report.py:L1-L66] --imports (extracted)--> PySide6.QtGui [referência não resolvida]
- src/archivia/gui_expanding_report.py [src/archivia/gui_expanding_report.py:L1-L66] --imports (extracted)--> PySide6.QtWidgets [referência não resolvida]
- src/archivia/gui_expanding_report.py [src/archivia/gui_expanding_report.py:L1-L66] --imports (extracted)--> math [referência não resolvida]
- src/archivia/gui_expanding_report.py#ExpandingReport [src/archivia/gui_expanding_report.py:L17-L65] --contains (extracted)--> src/archivia/gui_expanding_report.py#ExpandingReport.__init__ [src/archivia/gui_expanding_report.py:L20-L29]
- src/archivia/gui_expanding_report.py#ExpandingReport [src/archivia/gui_expanding_report.py:L17-L65] --contains (extracted)--> src/archivia/gui_expanding_report.py#ExpandingReport._update_height [src/archivia/gui_expanding_report.py:L31-L55]
- src/archivia/gui_expanding_report.py#ExpandingReport [src/archivia/gui_expanding_report.py:L17-L65] --contains (extracted)--> src/archivia/gui_expanding_report.py#ExpandingReport.resizeEvent [src/archivia/gui_expanding_report.py:L61-L65]
- src/archivia/gui_expanding_report.py#ExpandingReport [src/archivia/gui_expanding_report.py:L17-L65] --contains (extracted)--> src/archivia/gui_expanding_report.py#ExpandingReport.showEvent [src/archivia/gui_expanding_report.py:L57-L59]
- src/archivia/gui_expanding_report.py#ExpandingReport [src/archivia/gui_expanding_report.py:L17-L65] --extends (inferred)--> QPlainTextEdit [referência não resolvida]
- src/archivia/gui_expanding_report.py#ExpandingReport.resizeEvent [src/archivia/gui_expanding_report.py:L61-L65] --calls (extracted)--> src/archivia/gui_expanding_report.py#ExpandingReport._update_height [src/archivia/gui_expanding_report.py:L31-L55]
- src/archivia/gui_expanding_report.py#ExpandingReport.showEvent [src/archivia/gui_expanding_report.py:L57-L59] --calls (extracted)--> src/archivia/gui_expanding_report.py#ExpandingReport._update_height [src/archivia/gui_expanding_report.py:L31-L55]

## Relações de entrada

- src/archivia/gui.py#ArchivIAWindow.__init__ [src/archivia/gui.py:L54-L1064] --calls (inferred)--> src/archivia/gui_expanding_report.py#ExpandingReport [src/archivia/gui_expanding_report.py:L17-L65]
- src/archivia/gui_expanding_report.py [src/archivia/gui_expanding_report.py:L1-L66] --contains (extracted)--> src/archivia/gui_expanding_report.py#ExpandingReport [src/archivia/gui_expanding_report.py:L17-L65]
- src/archivia/gui_expanding_report.py#ExpandingReport [src/archivia/gui_expanding_report.py:L17-L65] --contains (extracted)--> src/archivia/gui_expanding_report.py#ExpandingReport.__init__ [src/archivia/gui_expanding_report.py:L20-L29]
- src/archivia/gui_expanding_report.py#ExpandingReport [src/archivia/gui_expanding_report.py:L17-L65] --contains (extracted)--> src/archivia/gui_expanding_report.py#ExpandingReport._update_height [src/archivia/gui_expanding_report.py:L31-L55]
- src/archivia/gui_expanding_report.py#ExpandingReport [src/archivia/gui_expanding_report.py:L17-L65] --contains (extracted)--> src/archivia/gui_expanding_report.py#ExpandingReport.resizeEvent [src/archivia/gui_expanding_report.py:L61-L65]
- src/archivia/gui_expanding_report.py#ExpandingReport [src/archivia/gui_expanding_report.py:L17-L65] --contains (extracted)--> src/archivia/gui_expanding_report.py#ExpandingReport.showEvent [src/archivia/gui_expanding_report.py:L57-L59]
- src/archivia/gui_expanding_report.py#ExpandingReport.resizeEvent [src/archivia/gui_expanding_report.py:L61-L65] --calls (extracted)--> src/archivia/gui_expanding_report.py#ExpandingReport._update_height [src/archivia/gui_expanding_report.py:L31-L55]
- src/archivia/gui_expanding_report.py#ExpandingReport.showEvent [src/archivia/gui_expanding_report.py:L57-L59] --calls (extracted)--> src/archivia/gui_expanding_report.py#ExpandingReport._update_height [src/archivia/gui_expanding_report.py:L31-L55]
- tests/test_gui_expanding_report_v2.py#ExpandingReportTests.test_height_grows_to_fit_full_report [tests/test_gui_expanding_report_v2.py:L37-L46] --calls (inferred)--> src/archivia/gui_expanding_report.py#ExpandingReport [src/archivia/gui_expanding_report.py:L17-L65]
- tests/test_gui_expanding_report_v2.py#ExpandingReportTests.test_readonly_and_no_internal_scrollbar [tests/test_gui_expanding_report_v2.py:L24-L35] --calls (inferred)--> src/archivia/gui_expanding_report.py#ExpandingReport [src/archivia/gui_expanding_report.py:L17-L65]
- tests/test_gui_expanding_report_v2.py#ExpandingReportTests.test_report_recalculates_after_text_and_width_change [tests/test_gui_expanding_report_v2.py:L48-L70] --calls (inferred)--> src/archivia/gui_expanding_report.py#ExpandingReport [src/archivia/gui_expanding_report.py:L17-L65]
