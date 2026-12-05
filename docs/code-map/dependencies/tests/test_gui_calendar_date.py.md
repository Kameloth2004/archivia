# tests/test_gui_calendar_date.py

## Símbolos

- tests/test_gui_calendar_date.py [tests/test_gui_calendar_date.py:L1-L71]
- tests/test_gui_calendar_date.py#CalendarDateEditTests [tests/test_gui_calendar_date.py:L19-L66]
- tests/test_gui_calendar_date.py#CalendarDateEditTests.setUpClass [tests/test_gui_calendar_date.py:L21-L22]
- tests/test_gui_calendar_date.py#CalendarDateEditTests.test_blank_and_clear_remain_optional [tests/test_gui_calendar_date.py:L47-L57]
- tests/test_gui_calendar_date.py#CalendarDateEditTests.test_calendar_choice_uses_regional_format_and_emits_search [tests/test_gui_calendar_date.py:L24-L36]
- tests/test_gui_calendar_date.py#CalendarDateEditTests.test_change_format_keeps_same_iso_day [tests/test_gui_calendar_date.py:L38-L45]
- tests/test_gui_calendar_date.py#CalendarDateEditTests.test_invalid_and_incomplete_date_not_silently_reinterpreted [tests/test_gui_calendar_date.py:L59-L66]

## Relações de saída

- tests/test_gui_calendar_date.py [tests/test_gui_calendar_date.py:L1-L71] --contains (extracted)--> tests/test_gui_calendar_date.py#CalendarDateEditTests [tests/test_gui_calendar_date.py:L19-L66]
- tests/test_gui_calendar_date.py [tests/test_gui_calendar_date.py:L1-L71] --imports (extracted)--> PySide6.QtCore [referência não resolvida]
- tests/test_gui_calendar_date.py [tests/test_gui_calendar_date.py:L1-L71] --imports (extracted)--> PySide6.QtWidgets [referência não resolvida]
- tests/test_gui_calendar_date.py [tests/test_gui_calendar_date.py:L1-L71] --imports (extracted)--> archivia.gui_date_field [referência não resolvida]
- tests/test_gui_calendar_date.py [tests/test_gui_calendar_date.py:L1-L71] --imports (extracted)--> os [referência não resolvida]
- tests/test_gui_calendar_date.py [tests/test_gui_calendar_date.py:L1-L71] --imports (extracted)--> unittest [referência não resolvida]
- tests/test_gui_calendar_date.py#CalendarDateEditTests [tests/test_gui_calendar_date.py:L19-L66] --contains (extracted)--> tests/test_gui_calendar_date.py#CalendarDateEditTests.setUpClass [tests/test_gui_calendar_date.py:L21-L22]
- tests/test_gui_calendar_date.py#CalendarDateEditTests [tests/test_gui_calendar_date.py:L19-L66] --contains (extracted)--> tests/test_gui_calendar_date.py#CalendarDateEditTests.test_blank_and_clear_remain_optional [tests/test_gui_calendar_date.py:L47-L57]
- tests/test_gui_calendar_date.py#CalendarDateEditTests [tests/test_gui_calendar_date.py:L19-L66] --contains (extracted)--> tests/test_gui_calendar_date.py#CalendarDateEditTests.test_calendar_choice_uses_regional_format_and_emits_search [tests/test_gui_calendar_date.py:L24-L36]
- tests/test_gui_calendar_date.py#CalendarDateEditTests [tests/test_gui_calendar_date.py:L19-L66] --contains (extracted)--> tests/test_gui_calendar_date.py#CalendarDateEditTests.test_change_format_keeps_same_iso_day [tests/test_gui_calendar_date.py:L38-L45]
- tests/test_gui_calendar_date.py#CalendarDateEditTests [tests/test_gui_calendar_date.py:L19-L66] --contains (extracted)--> tests/test_gui_calendar_date.py#CalendarDateEditTests.test_invalid_and_incomplete_date_not_silently_reinterpreted [tests/test_gui_calendar_date.py:L59-L66]
- tests/test_gui_calendar_date.py#CalendarDateEditTests.test_blank_and_clear_remain_optional [tests/test_gui_calendar_date.py:L47-L57] --calls (inferred)--> src/archivia/gui_date_field.py#CalendarDateEdit._clear_from_menu [src/archivia/gui_date_field.py:L81-L84]
- tests/test_gui_calendar_date.py#CalendarDateEditTests.test_calendar_choice_uses_regional_format_and_emits_search [tests/test_gui_calendar_date.py:L24-L36] --calls (inferred)--> src/archivia/gui_date_field.py#CalendarDateEdit._date_chosen [src/archivia/gui_date_field.py:L73-L79]

## Relações de entrada

- tests/test_gui_calendar_date.py [tests/test_gui_calendar_date.py:L1-L71] --contains (extracted)--> tests/test_gui_calendar_date.py#CalendarDateEditTests [tests/test_gui_calendar_date.py:L19-L66]
- tests/test_gui_calendar_date.py#CalendarDateEditTests [tests/test_gui_calendar_date.py:L19-L66] --contains (extracted)--> tests/test_gui_calendar_date.py#CalendarDateEditTests.setUpClass [tests/test_gui_calendar_date.py:L21-L22]
- tests/test_gui_calendar_date.py#CalendarDateEditTests [tests/test_gui_calendar_date.py:L19-L66] --contains (extracted)--> tests/test_gui_calendar_date.py#CalendarDateEditTests.test_blank_and_clear_remain_optional [tests/test_gui_calendar_date.py:L47-L57]
- tests/test_gui_calendar_date.py#CalendarDateEditTests [tests/test_gui_calendar_date.py:L19-L66] --contains (extracted)--> tests/test_gui_calendar_date.py#CalendarDateEditTests.test_calendar_choice_uses_regional_format_and_emits_search [tests/test_gui_calendar_date.py:L24-L36]
- tests/test_gui_calendar_date.py#CalendarDateEditTests [tests/test_gui_calendar_date.py:L19-L66] --contains (extracted)--> tests/test_gui_calendar_date.py#CalendarDateEditTests.test_change_format_keeps_same_iso_day [tests/test_gui_calendar_date.py:L38-L45]
- tests/test_gui_calendar_date.py#CalendarDateEditTests [tests/test_gui_calendar_date.py:L19-L66] --contains (extracted)--> tests/test_gui_calendar_date.py#CalendarDateEditTests.test_invalid_and_incomplete_date_not_silently_reinterpreted [tests/test_gui_calendar_date.py:L59-L66]
