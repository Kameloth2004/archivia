# src/archivia/gui_date_field.py

## Símbolos

- src/archivia/gui_date_field.py [src/archivia/gui_date_field.py:L1-L85]
- src/archivia/gui_date_field.py#CalendarDateEdit [src/archivia/gui_date_field.py:L15-L84]
- src/archivia/gui_date_field.py#CalendarDateEdit.__init__ [src/archivia/gui_date_field.py:L18-L44]
- src/archivia/gui_date_field.py#CalendarDateEdit._clear_from_menu [src/archivia/gui_date_field.py:L81-L84]
- src/archivia/gui_date_field.py#CalendarDateEdit._date_chosen [src/archivia/gui_date_field.py:L73-L79]
- src/archivia/gui_date_field.py#CalendarDateEdit._show_calendar [src/archivia/gui_date_field.py:L61-L71]
- src/archivia/gui_date_field.py#CalendarDateEdit.set_date_format [src/archivia/gui_date_field.py:L46-L59]

## Relações de saída

- src/archivia/gui_date_field.py [src/archivia/gui_date_field.py:L1-L85] --contains (extracted)--> src/archivia/gui_date_field.py#CalendarDateEdit [src/archivia/gui_date_field.py:L15-L84]
- src/archivia/gui_date_field.py [src/archivia/gui_date_field.py:L1-L85] --imports (extracted)--> .date_formats [referência não resolvida]
- src/archivia/gui_date_field.py [src/archivia/gui_date_field.py:L1-L85] --imports (extracted)--> .gui_icons [referência não resolvida]
- src/archivia/gui_date_field.py [src/archivia/gui_date_field.py:L1-L85] --imports (extracted)--> PySide6.QtCore [referência não resolvida]
- src/archivia/gui_date_field.py [src/archivia/gui_date_field.py:L1-L85] --imports (extracted)--> PySide6.QtWidgets [referência não resolvida]
- src/archivia/gui_date_field.py#CalendarDateEdit [src/archivia/gui_date_field.py:L15-L84] --contains (extracted)--> src/archivia/gui_date_field.py#CalendarDateEdit.__init__ [src/archivia/gui_date_field.py:L18-L44]
- src/archivia/gui_date_field.py#CalendarDateEdit [src/archivia/gui_date_field.py:L15-L84] --contains (extracted)--> src/archivia/gui_date_field.py#CalendarDateEdit._clear_from_menu [src/archivia/gui_date_field.py:L81-L84]
- src/archivia/gui_date_field.py#CalendarDateEdit [src/archivia/gui_date_field.py:L15-L84] --contains (extracted)--> src/archivia/gui_date_field.py#CalendarDateEdit._date_chosen [src/archivia/gui_date_field.py:L73-L79]
- src/archivia/gui_date_field.py#CalendarDateEdit [src/archivia/gui_date_field.py:L15-L84] --contains (extracted)--> src/archivia/gui_date_field.py#CalendarDateEdit._show_calendar [src/archivia/gui_date_field.py:L61-L71]
- src/archivia/gui_date_field.py#CalendarDateEdit [src/archivia/gui_date_field.py:L15-L84] --contains (extracted)--> src/archivia/gui_date_field.py#CalendarDateEdit.set_date_format [src/archivia/gui_date_field.py:L46-L59]
- src/archivia/gui_date_field.py#CalendarDateEdit [src/archivia/gui_date_field.py:L15-L84] --extends (inferred)--> QLineEdit [referência não resolvida]
- src/archivia/gui_date_field.py#CalendarDateEdit.__init__ [src/archivia/gui_date_field.py:L18-L44] --calls (inferred)--> src/archivia/date_formats.py#date_input_mask [src/archivia/date_formats.py:L20-L24]
- src/archivia/gui_date_field.py#CalendarDateEdit.__init__ [src/archivia/gui_date_field.py:L18-L44] --calls (inferred)--> src/archivia/gui_icons.py#icon_for [src/archivia/gui_icons.py:L12-L143]
- src/archivia/gui_date_field.py#CalendarDateEdit._date_chosen [src/archivia/gui_date_field.py:L73-L79] --calls (inferred)--> src/archivia/date_formats.py#display_date [src/archivia/date_formats.py:L56-L61]
- src/archivia/gui_date_field.py#CalendarDateEdit._show_calendar [src/archivia/gui_date_field.py:L61-L71] --calls (inferred)--> src/archivia/date_formats.py#parse_user_date [src/archivia/date_formats.py:L36-L53]
- src/archivia/gui_date_field.py#CalendarDateEdit.set_date_format [src/archivia/gui_date_field.py:L46-L59] --calls (inferred)--> src/archivia/date_formats.py#date_input_mask [src/archivia/date_formats.py:L20-L24]
- src/archivia/gui_date_field.py#CalendarDateEdit.set_date_format [src/archivia/gui_date_field.py:L46-L59] --calls (inferred)--> src/archivia/date_formats.py#display_date [src/archivia/date_formats.py:L56-L61]
- src/archivia/gui_date_field.py#CalendarDateEdit.set_date_format [src/archivia/gui_date_field.py:L46-L59] --calls (inferred)--> src/archivia/date_formats.py#parse_user_date [src/archivia/date_formats.py:L36-L53]

## Relações de entrada

- src/archivia/gui_date_field.py [src/archivia/gui_date_field.py:L1-L85] --contains (extracted)--> src/archivia/gui_date_field.py#CalendarDateEdit [src/archivia/gui_date_field.py:L15-L84]
- src/archivia/gui_date_field.py#CalendarDateEdit [src/archivia/gui_date_field.py:L15-L84] --contains (extracted)--> src/archivia/gui_date_field.py#CalendarDateEdit.__init__ [src/archivia/gui_date_field.py:L18-L44]
- src/archivia/gui_date_field.py#CalendarDateEdit [src/archivia/gui_date_field.py:L15-L84] --contains (extracted)--> src/archivia/gui_date_field.py#CalendarDateEdit._clear_from_menu [src/archivia/gui_date_field.py:L81-L84]
- src/archivia/gui_date_field.py#CalendarDateEdit [src/archivia/gui_date_field.py:L15-L84] --contains (extracted)--> src/archivia/gui_date_field.py#CalendarDateEdit._date_chosen [src/archivia/gui_date_field.py:L73-L79]
- src/archivia/gui_date_field.py#CalendarDateEdit [src/archivia/gui_date_field.py:L15-L84] --contains (extracted)--> src/archivia/gui_date_field.py#CalendarDateEdit._show_calendar [src/archivia/gui_date_field.py:L61-L71]
- src/archivia/gui_date_field.py#CalendarDateEdit [src/archivia/gui_date_field.py:L15-L84] --contains (extracted)--> src/archivia/gui_date_field.py#CalendarDateEdit.set_date_format [src/archivia/gui_date_field.py:L46-L59]
- tests/test_gui_calendar_date.py#CalendarDateEditTests.test_blank_and_clear_remain_optional [tests/test_gui_calendar_date.py:L47-L57] --calls (inferred)--> src/archivia/gui_date_field.py#CalendarDateEdit._clear_from_menu [src/archivia/gui_date_field.py:L81-L84]
- tests/test_gui_calendar_date.py#CalendarDateEditTests.test_calendar_choice_uses_regional_format_and_emits_search [tests/test_gui_calendar_date.py:L24-L36] --calls (inferred)--> src/archivia/gui_date_field.py#CalendarDateEdit._date_chosen [src/archivia/gui_date_field.py:L73-L79]
