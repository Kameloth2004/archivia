# tests/test_gui_restoration.py

## Símbolos

- tests/test_gui_restoration.py [tests/test_gui_restoration.py:L1-L71]
- tests/test_gui_restoration.py#RestorationGuiTests [tests/test_gui_restoration.py:L14-L70]
- tests/test_gui_restoration.py#RestorationGuiTests.test_filter_parameters_match_motor [tests/test_gui_restoration.py:L23-L32]
- tests/test_gui_restoration.py#RestorationGuiTests.test_filter_preserves_alpha_and_invisible_pixels [tests/test_gui_restoration.py:L56-L70]
- tests/test_gui_restoration.py#RestorationGuiTests.test_filter_preserves_alpha_and_invisible_pixels.mock_filter [tests/test_gui_restoration.py:L62-L64]
- tests/test_gui_restoration.py#RestorationGuiTests.test_load_png_with_alpha [tests/test_gui_restoration.py:L43-L54]
- tests/test_gui_restoration.py#RestorationGuiTests.test_rgb_pixel_order_and_copy [tests/test_gui_restoration.py:L15-L21]
- tests/test_gui_restoration.py#RestorationGuiTests.test_rgba_pixel_order_and_copy [tests/test_gui_restoration.py:L35-L41]

## Relações de saída

- tests/test_gui_restoration.py [tests/test_gui_restoration.py:L1-L71] --contains (extracted)--> tests/test_gui_restoration.py#RestorationGuiTests [tests/test_gui_restoration.py:L14-L70]
- tests/test_gui_restoration.py [tests/test_gui_restoration.py:L1-L71] --imports (extracted)--> PySide6.QtGui [referência não resolvida]
- tests/test_gui_restoration.py [tests/test_gui_restoration.py:L1-L71] --imports (extracted)--> archivia [referência não resolvida]
- tests/test_gui_restoration.py [tests/test_gui_restoration.py:L1-L71] --imports (extracted)--> archivia.gui_restoration [referência não resolvida]
- tests/test_gui_restoration.py [tests/test_gui_restoration.py:L1-L71] --imports (extracted)--> inspect [referência não resolvida]
- tests/test_gui_restoration.py [tests/test_gui_restoration.py:L1-L71] --imports (extracted)--> pathlib [referência não resolvida]
- tests/test_gui_restoration.py [tests/test_gui_restoration.py:L1-L71] --imports (extracted)--> tempfile [referência não resolvida]
- tests/test_gui_restoration.py [tests/test_gui_restoration.py:L1-L71] --imports (extracted)--> unittest [referência não resolvida]
- tests/test_gui_restoration.py#RestorationGuiTests [tests/test_gui_restoration.py:L14-L70] --contains (extracted)--> tests/test_gui_restoration.py#RestorationGuiTests.test_filter_parameters_match_motor [tests/test_gui_restoration.py:L23-L32]
- tests/test_gui_restoration.py#RestorationGuiTests [tests/test_gui_restoration.py:L14-L70] --contains (extracted)--> tests/test_gui_restoration.py#RestorationGuiTests.test_filter_preserves_alpha_and_invisible_pixels [tests/test_gui_restoration.py:L56-L70]
- tests/test_gui_restoration.py#RestorationGuiTests [tests/test_gui_restoration.py:L14-L70] --contains (extracted)--> tests/test_gui_restoration.py#RestorationGuiTests.test_load_png_with_alpha [tests/test_gui_restoration.py:L43-L54]
- tests/test_gui_restoration.py#RestorationGuiTests [tests/test_gui_restoration.py:L14-L70] --contains (extracted)--> tests/test_gui_restoration.py#RestorationGuiTests.test_rgb_pixel_order_and_copy [tests/test_gui_restoration.py:L15-L21]
- tests/test_gui_restoration.py#RestorationGuiTests [tests/test_gui_restoration.py:L14-L70] --contains (extracted)--> tests/test_gui_restoration.py#RestorationGuiTests.test_rgba_pixel_order_and_copy [tests/test_gui_restoration.py:L35-L41]
- tests/test_gui_restoration.py#RestorationGuiTests.test_filter_preserves_alpha_and_invisible_pixels [tests/test_gui_restoration.py:L56-L70] --calls (inferred)--> src/archivia/gui_restoration.py#apply_preview_filter [src/archivia/gui_restoration.py:L119-L129]
- tests/test_gui_restoration.py#RestorationGuiTests.test_filter_preserves_alpha_and_invisible_pixels [tests/test_gui_restoration.py:L56-L70] --contains (extracted)--> tests/test_gui_restoration.py#RestorationGuiTests.test_filter_preserves_alpha_and_invisible_pixels.mock_filter [tests/test_gui_restoration.py:L62-L64]
- tests/test_gui_restoration.py#RestorationGuiTests.test_load_png_with_alpha [tests/test_gui_restoration.py:L43-L54] --calls (inferred)--> src/archivia/gui_restoration.py#array_to_image [src/archivia/gui_restoration.py:L109-L116]
- tests/test_gui_restoration.py#RestorationGuiTests.test_load_png_with_alpha [tests/test_gui_restoration.py:L43-L54] --calls (inferred)--> src/archivia/gui_restoration.py#load_restoration_image [src/archivia/gui_restoration.py:L85-L106]
- tests/test_gui_restoration.py#RestorationGuiTests.test_rgb_pixel_order_and_copy [tests/test_gui_restoration.py:L15-L21] --calls (inferred)--> src/archivia/gui_restoration.py#array_to_image [src/archivia/gui_restoration.py:L109-L116]
- tests/test_gui_restoration.py#RestorationGuiTests.test_rgba_pixel_order_and_copy [tests/test_gui_restoration.py:L35-L41] --calls (inferred)--> src/archivia/gui_restoration.py#array_to_image [src/archivia/gui_restoration.py:L109-L116]

## Relações de entrada

- tests/test_gui_restoration.py [tests/test_gui_restoration.py:L1-L71] --contains (extracted)--> tests/test_gui_restoration.py#RestorationGuiTests [tests/test_gui_restoration.py:L14-L70]
- tests/test_gui_restoration.py#RestorationGuiTests [tests/test_gui_restoration.py:L14-L70] --contains (extracted)--> tests/test_gui_restoration.py#RestorationGuiTests.test_filter_parameters_match_motor [tests/test_gui_restoration.py:L23-L32]
- tests/test_gui_restoration.py#RestorationGuiTests [tests/test_gui_restoration.py:L14-L70] --contains (extracted)--> tests/test_gui_restoration.py#RestorationGuiTests.test_filter_preserves_alpha_and_invisible_pixels [tests/test_gui_restoration.py:L56-L70]
- tests/test_gui_restoration.py#RestorationGuiTests [tests/test_gui_restoration.py:L14-L70] --contains (extracted)--> tests/test_gui_restoration.py#RestorationGuiTests.test_load_png_with_alpha [tests/test_gui_restoration.py:L43-L54]
- tests/test_gui_restoration.py#RestorationGuiTests [tests/test_gui_restoration.py:L14-L70] --contains (extracted)--> tests/test_gui_restoration.py#RestorationGuiTests.test_rgb_pixel_order_and_copy [tests/test_gui_restoration.py:L15-L21]
- tests/test_gui_restoration.py#RestorationGuiTests [tests/test_gui_restoration.py:L14-L70] --contains (extracted)--> tests/test_gui_restoration.py#RestorationGuiTests.test_rgba_pixel_order_and_copy [tests/test_gui_restoration.py:L35-L41]
- tests/test_gui_restoration.py#RestorationGuiTests.test_filter_preserves_alpha_and_invisible_pixels [tests/test_gui_restoration.py:L56-L70] --contains (extracted)--> tests/test_gui_restoration.py#RestorationGuiTests.test_filter_preserves_alpha_and_invisible_pixels.mock_filter [tests/test_gui_restoration.py:L62-L64]
