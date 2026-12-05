# tests/test_gui_restoration_layout.py

## Símbolos

- tests/test_gui_restoration_layout.py [tests/test_gui_restoration_layout.py:L1-L57]
- tests/test_gui_restoration_layout.py#LayoutTests [tests/test_gui_restoration_layout.py:L14-L56]
- tests/test_gui_restoration_layout.py#LayoutTests.setUpClass [tests/test_gui_restoration_layout.py:L16-L17]
- tests/test_gui_restoration_layout.py#LayoutTests.test_categories_cover_all_tools_once [tests/test_gui_restoration_layout.py:L19-L22]
- tests/test_gui_restoration_layout.py#LayoutTests.test_decimal_slider [tests/test_gui_restoration_layout.py:L46-L56]
- tests/test_gui_restoration_layout.py#LayoutTests.test_integer_slider [tests/test_gui_restoration_layout.py:L35-L44]
- tests/test_gui_restoration_layout.py#LayoutTests.test_navigation [tests/test_gui_restoration_layout.py:L24-L33]

## Relações de saída

- tests/test_gui_restoration_layout.py [tests/test_gui_restoration_layout.py:L1-L57] --contains (extracted)--> tests/test_gui_restoration_layout.py#LayoutTests [tests/test_gui_restoration_layout.py:L14-L56]
- tests/test_gui_restoration_layout.py [tests/test_gui_restoration_layout.py:L1-L57] --imports (extracted)--> PySide6.QtWidgets [referência não resolvida]
- tests/test_gui_restoration_layout.py [tests/test_gui_restoration_layout.py:L1-L57] --imports (extracted)--> archivia.gui_restoration [referência não resolvida]
- tests/test_gui_restoration_layout.py [tests/test_gui_restoration_layout.py:L1-L57] --imports (extracted)--> archivia.gui_restoration_layout [referência não resolvida]
- tests/test_gui_restoration_layout.py [tests/test_gui_restoration_layout.py:L1-L57] --imports (extracted)--> os [referência não resolvida]
- tests/test_gui_restoration_layout.py [tests/test_gui_restoration_layout.py:L1-L57] --imports (extracted)--> unittest [referência não resolvida]
- tests/test_gui_restoration_layout.py#LayoutTests [tests/test_gui_restoration_layout.py:L14-L56] --contains (extracted)--> tests/test_gui_restoration_layout.py#LayoutTests.setUpClass [tests/test_gui_restoration_layout.py:L16-L17]
- tests/test_gui_restoration_layout.py#LayoutTests [tests/test_gui_restoration_layout.py:L14-L56] --contains (extracted)--> tests/test_gui_restoration_layout.py#LayoutTests.test_categories_cover_all_tools_once [tests/test_gui_restoration_layout.py:L19-L22]
- tests/test_gui_restoration_layout.py#LayoutTests [tests/test_gui_restoration_layout.py:L14-L56] --contains (extracted)--> tests/test_gui_restoration_layout.py#LayoutTests.test_decimal_slider [tests/test_gui_restoration_layout.py:L46-L56]
- tests/test_gui_restoration_layout.py#LayoutTests [tests/test_gui_restoration_layout.py:L14-L56] --contains (extracted)--> tests/test_gui_restoration_layout.py#LayoutTests.test_integer_slider [tests/test_gui_restoration_layout.py:L35-L44]
- tests/test_gui_restoration_layout.py#LayoutTests [tests/test_gui_restoration_layout.py:L14-L56] --contains (extracted)--> tests/test_gui_restoration_layout.py#LayoutTests.test_navigation [tests/test_gui_restoration_layout.py:L24-L33]
- tests/test_gui_restoration_layout.py#LayoutTests.test_decimal_slider [tests/test_gui_restoration_layout.py:L46-L56] --calls (inferred)--> src/archivia/gui_restoration_layout.py#slider_field [src/archivia/gui_restoration_layout.py:L103-L159]
- tests/test_gui_restoration_layout.py#LayoutTests.test_integer_slider [tests/test_gui_restoration_layout.py:L35-L44] --calls (inferred)--> src/archivia/gui_restoration_layout.py#slider_field [src/archivia/gui_restoration_layout.py:L103-L159]
- tests/test_gui_restoration_layout.py#LayoutTests.test_navigation [tests/test_gui_restoration_layout.py:L24-L33] --calls (inferred)--> src/archivia/gui_restoration_layout.py#ToolNavigator [src/archivia/gui_restoration_layout.py:L188-L223]
- tests/test_gui_restoration_layout.py#LayoutTests.test_navigation [tests/test_gui_restoration_layout.py:L24-L33] --calls (inferred)--> src/archivia/gui_restoration_layout.py#ToolNavigator.select_tool [src/archivia/gui_restoration_layout.py:L216-L223]

## Relações de entrada

- tests/test_gui_restoration_layout.py [tests/test_gui_restoration_layout.py:L1-L57] --contains (extracted)--> tests/test_gui_restoration_layout.py#LayoutTests [tests/test_gui_restoration_layout.py:L14-L56]
- tests/test_gui_restoration_layout.py#LayoutTests [tests/test_gui_restoration_layout.py:L14-L56] --contains (extracted)--> tests/test_gui_restoration_layout.py#LayoutTests.setUpClass [tests/test_gui_restoration_layout.py:L16-L17]
- tests/test_gui_restoration_layout.py#LayoutTests [tests/test_gui_restoration_layout.py:L14-L56] --contains (extracted)--> tests/test_gui_restoration_layout.py#LayoutTests.test_categories_cover_all_tools_once [tests/test_gui_restoration_layout.py:L19-L22]
- tests/test_gui_restoration_layout.py#LayoutTests [tests/test_gui_restoration_layout.py:L14-L56] --contains (extracted)--> tests/test_gui_restoration_layout.py#LayoutTests.test_decimal_slider [tests/test_gui_restoration_layout.py:L46-L56]
- tests/test_gui_restoration_layout.py#LayoutTests [tests/test_gui_restoration_layout.py:L14-L56] --contains (extracted)--> tests/test_gui_restoration_layout.py#LayoutTests.test_integer_slider [tests/test_gui_restoration_layout.py:L35-L44]
- tests/test_gui_restoration_layout.py#LayoutTests [tests/test_gui_restoration_layout.py:L14-L56] --contains (extracted)--> tests/test_gui_restoration_layout.py#LayoutTests.test_navigation [tests/test_gui_restoration_layout.py:L24-L33]
