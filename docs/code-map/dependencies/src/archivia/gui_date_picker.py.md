# src/archivia/gui_date_picker.py

## Símbolos

- src/archivia/gui_date_picker.py [src/archivia/gui_date_picker.py:L1-L110]
- src/archivia/gui_date_picker.py#CalendarDateEdit [src/archivia/gui_date_picker.py:L17-L109]
- src/archivia/gui_date_picker.py#CalendarDateEdit.__init__ [src/archivia/gui_date_picker.py:L26-L65]
- src/archivia/gui_date_picker.py#CalendarDateEdit._clear_date [src/archivia/gui_date_picker.py:L106-L109]
- src/archivia/gui_date_picker.py#CalendarDateEdit._select_date [src/archivia/gui_date_picker.py:L94-L101]
- src/archivia/gui_date_picker.py#CalendarDateEdit._select_today [src/archivia/gui_date_picker.py:L103-L104]
- src/archivia/gui_date_picker.py#CalendarDateEdit._show_calendar [src/archivia/gui_date_picker.py:L75-L92]
- src/archivia/gui_date_picker.py#CalendarDateEdit.set_date_format [src/archivia/gui_date_picker.py:L67-L73]

## Relações de saída

- src/archivia/gui_date_picker.py [src/archivia/gui_date_picker.py:L1-L110] --contains (extracted)--> src/archivia/gui_date_picker.py#CalendarDateEdit [src/archivia/gui_date_picker.py:L17-L109]
- src/archivia/gui_date_picker.py [src/archivia/gui_date_picker.py:L1-L110] --imports (extracted)--> .date_formats [referência não resolvida]
- src/archivia/gui_date_picker.py [src/archivia/gui_date_picker.py:L1-L110] --imports (extracted)--> .gui_icons [referência não resolvida]
- src/archivia/gui_date_picker.py [src/archivia/gui_date_picker.py:L1-L110] --imports (extracted)--> PySide6.QtCore [referência não resolvida]
- src/archivia/gui_date_picker.py [src/archivia/gui_date_picker.py:L1-L110] --imports (extracted)--> PySide6.QtWidgets [referência não resolvida]
- src/archivia/gui_date_picker.py#CalendarDateEdit [src/archivia/gui_date_picker.py:L17-L109] --contains (extracted)--> src/archivia/gui_date_picker.py#CalendarDateEdit.__init__ [src/archivia/gui_date_picker.py:L26-L65]
- src/archivia/gui_date_picker.py#CalendarDateEdit [src/archivia/gui_date_picker.py:L17-L109] --contains (extracted)--> src/archivia/gui_date_picker.py#CalendarDateEdit._clear_date [src/archivia/gui_date_picker.py:L106-L109]
- src/archivia/gui_date_picker.py#CalendarDateEdit [src/archivia/gui_date_picker.py:L17-L109] --contains (extracted)--> src/archivia/gui_date_picker.py#CalendarDateEdit._select_date [src/archivia/gui_date_picker.py:L94-L101]
- src/archivia/gui_date_picker.py#CalendarDateEdit [src/archivia/gui_date_picker.py:L17-L109] --contains (extracted)--> src/archivia/gui_date_picker.py#CalendarDateEdit._select_today [src/archivia/gui_date_picker.py:L103-L104]
- src/archivia/gui_date_picker.py#CalendarDateEdit [src/archivia/gui_date_picker.py:L17-L109] --contains (extracted)--> src/archivia/gui_date_picker.py#CalendarDateEdit._show_calendar [src/archivia/gui_date_picker.py:L75-L92]
- src/archivia/gui_date_picker.py#CalendarDateEdit [src/archivia/gui_date_picker.py:L17-L109] --contains (extracted)--> src/archivia/gui_date_picker.py#CalendarDateEdit.set_date_format [src/archivia/gui_date_picker.py:L67-L73]
- src/archivia/gui_date_picker.py#CalendarDateEdit [src/archivia/gui_date_picker.py:L17-L109] --extends (inferred)--> QLineEdit [referência não resolvida]
- src/archivia/gui_date_picker.py#CalendarDateEdit.__init__ [src/archivia/gui_date_picker.py:L26-L65] --calls (extracted)--> src/archivia/gui_date_picker.py#CalendarDateEdit.set_date_format [src/archivia/gui_date_picker.py:L67-L73]
- src/archivia/gui_date_picker.py#CalendarDateEdit.__init__ [src/archivia/gui_date_picker.py:L26-L65] --calls (inferred)--> src/archivia/gui_icons.py#icon_for [src/archivia/gui_icons.py:L12-L143]
- src/archivia/gui_date_picker.py#CalendarDateEdit._select_date [src/archivia/gui_date_picker.py:L94-L101] --calls (inferred)--> src/archivia/date_formats.py#display_date [src/archivia/date_formats.py:L56-L61]
- src/archivia/gui_date_picker.py#CalendarDateEdit._select_today [src/archivia/gui_date_picker.py:L103-L104] --calls (extracted)--> src/archivia/gui_date_picker.py#CalendarDateEdit._select_date [src/archivia/gui_date_picker.py:L94-L101]
- src/archivia/gui_date_picker.py#CalendarDateEdit._show_calendar [src/archivia/gui_date_picker.py:L75-L92] --calls (inferred)--> src/archivia/date_formats.py#parse_user_date [src/archivia/date_formats.py:L36-L53]
- src/archivia/gui_date_picker.py#CalendarDateEdit.set_date_format [src/archivia/gui_date_picker.py:L67-L73] --calls (inferred)--> src/archivia/date_formats.py#date_input_mask [src/archivia/date_formats.py:L20-L24]

## Relações de entrada

- src/archivia/gui_date_picker.py [src/archivia/gui_date_picker.py:L1-L110] --contains (extracted)--> src/archivia/gui_date_picker.py#CalendarDateEdit [src/archivia/gui_date_picker.py:L17-L109]
- src/archivia/gui_date_picker.py#CalendarDateEdit [src/archivia/gui_date_picker.py:L17-L109] --contains (extracted)--> src/archivia/gui_date_picker.py#CalendarDateEdit.__init__ [src/archivia/gui_date_picker.py:L26-L65]
- src/archivia/gui_date_picker.py#CalendarDateEdit [src/archivia/gui_date_picker.py:L17-L109] --contains (extracted)--> src/archivia/gui_date_picker.py#CalendarDateEdit._clear_date [src/archivia/gui_date_picker.py:L106-L109]
- src/archivia/gui_date_picker.py#CalendarDateEdit [src/archivia/gui_date_picker.py:L17-L109] --contains (extracted)--> src/archivia/gui_date_picker.py#CalendarDateEdit._select_date [src/archivia/gui_date_picker.py:L94-L101]
- src/archivia/gui_date_picker.py#CalendarDateEdit [src/archivia/gui_date_picker.py:L17-L109] --contains (extracted)--> src/archivia/gui_date_picker.py#CalendarDateEdit._select_today [src/archivia/gui_date_picker.py:L103-L104]
- src/archivia/gui_date_picker.py#CalendarDateEdit [src/archivia/gui_date_picker.py:L17-L109] --contains (extracted)--> src/archivia/gui_date_picker.py#CalendarDateEdit._show_calendar [src/archivia/gui_date_picker.py:L75-L92]
- src/archivia/gui_date_picker.py#CalendarDateEdit [src/archivia/gui_date_picker.py:L17-L109] --contains (extracted)--> src/archivia/gui_date_picker.py#CalendarDateEdit.set_date_format [src/archivia/gui_date_picker.py:L67-L73]
- src/archivia/gui_date_picker.py#CalendarDateEdit.__init__ [src/archivia/gui_date_picker.py:L26-L65] --calls (extracted)--> src/archivia/gui_date_picker.py#CalendarDateEdit.set_date_format [src/archivia/gui_date_picker.py:L67-L73]
- src/archivia/gui_date_picker.py#CalendarDateEdit._select_today [src/archivia/gui_date_picker.py:L103-L104] --calls (extracted)--> src/archivia/gui_date_picker.py#CalendarDateEdit._select_date [src/archivia/gui_date_picker.py:L94-L101]
