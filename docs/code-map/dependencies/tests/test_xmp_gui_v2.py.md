# tests/test_xmp_gui_v2.py

## Símbolos

- tests/test_xmp_gui_v2.py [tests/test_xmp_gui_v2.py:L1-L113]
- tests/test_xmp_gui_v2.py#XmpGuiTests [tests/test_xmp_gui_v2.py:L22-L108]
- tests/test_xmp_gui_v2.py#XmpGuiTests.setUp [tests/test_xmp_gui_v2.py:L27-L36]
- tests/test_xmp_gui_v2.py#XmpGuiTests.setUpClass [tests/test_xmp_gui_v2.py:L24-L25]
- tests/test_xmp_gui_v2.py#XmpGuiTests.tearDown [tests/test_xmp_gui_v2.py:L38-L39]
- tests/test_xmp_gui_v2.py#XmpGuiTests.test_explorer_button_appears_only_after_explicit_metadata_result [tests/test_xmp_gui_v2.py:L41-L62]
- tests/test_xmp_gui_v2.py#XmpGuiTests.test_fullscreen_viewer_resets_raw_on_next_file [tests/test_xmp_gui_v2.py:L64-L84]
- tests/test_xmp_gui_v2.py#XmpGuiTests.test_raw_dialog_displays_complete_exif_bytes_instead_of_hex_preview [tests/test_xmp_gui_v2.py:L86-L100]
- tests/test_xmp_gui_v2.py#XmpGuiTests.test_raw_dialog_shows_full_text_without_modifying_source_file [tests/test_xmp_gui_v2.py:L102-L108]

## Relações de saída

- tests/test_xmp_gui_v2.py [tests/test_xmp_gui_v2.py:L1-L113] --contains (extracted)--> tests/test_xmp_gui_v2.py#XmpGuiTests [tests/test_xmp_gui_v2.py:L22-L108]
- tests/test_xmp_gui_v2.py [tests/test_xmp_gui_v2.py:L1-L113] --imports (extracted)--> PySide6.QtWidgets [referência não resolvida]
- tests/test_xmp_gui_v2.py [tests/test_xmp_gui_v2.py:L1-L113] --imports (extracted)--> archivia.gui_explorer [referência não resolvida]
- tests/test_xmp_gui_v2.py [tests/test_xmp_gui_v2.py:L1-L113] --imports (extracted)--> archivia.gui_metadata_raw [referência não resolvida]
- tests/test_xmp_gui_v2.py [tests/test_xmp_gui_v2.py:L1-L113] --imports (extracted)--> archivia.gui_viewer [referência não resolvida]
- tests/test_xmp_gui_v2.py [tests/test_xmp_gui_v2.py:L1-L113] --imports (extracted)--> os [referência não resolvida]
- tests/test_xmp_gui_v2.py [tests/test_xmp_gui_v2.py:L1-L113] --imports (extracted)--> support [referência não resolvida]
- tests/test_xmp_gui_v2.py [tests/test_xmp_gui_v2.py:L1-L113] --imports (extracted)--> unittest [referência não resolvida]
- tests/test_xmp_gui_v2.py [tests/test_xmp_gui_v2.py:L1-L113] --imports (extracted)--> unittest.mock [referência não resolvida]
- tests/test_xmp_gui_v2.py#XmpGuiTests [tests/test_xmp_gui_v2.py:L22-L108] --contains (extracted)--> tests/test_xmp_gui_v2.py#XmpGuiTests.setUp [tests/test_xmp_gui_v2.py:L27-L36]
- tests/test_xmp_gui_v2.py#XmpGuiTests [tests/test_xmp_gui_v2.py:L22-L108] --contains (extracted)--> tests/test_xmp_gui_v2.py#XmpGuiTests.setUpClass [tests/test_xmp_gui_v2.py:L24-L25]
- tests/test_xmp_gui_v2.py#XmpGuiTests [tests/test_xmp_gui_v2.py:L22-L108] --contains (extracted)--> tests/test_xmp_gui_v2.py#XmpGuiTests.tearDown [tests/test_xmp_gui_v2.py:L38-L39]
- tests/test_xmp_gui_v2.py#XmpGuiTests [tests/test_xmp_gui_v2.py:L22-L108] --contains (extracted)--> tests/test_xmp_gui_v2.py#XmpGuiTests.test_explorer_button_appears_only_after_explicit_metadata_result [tests/test_xmp_gui_v2.py:L41-L62]
- tests/test_xmp_gui_v2.py#XmpGuiTests [tests/test_xmp_gui_v2.py:L22-L108] --contains (extracted)--> tests/test_xmp_gui_v2.py#XmpGuiTests.test_fullscreen_viewer_resets_raw_on_next_file [tests/test_xmp_gui_v2.py:L64-L84]
- tests/test_xmp_gui_v2.py#XmpGuiTests [tests/test_xmp_gui_v2.py:L22-L108] --contains (extracted)--> tests/test_xmp_gui_v2.py#XmpGuiTests.test_raw_dialog_displays_complete_exif_bytes_instead_of_hex_preview [tests/test_xmp_gui_v2.py:L86-L100]
- tests/test_xmp_gui_v2.py#XmpGuiTests [tests/test_xmp_gui_v2.py:L22-L108] --contains (extracted)--> tests/test_xmp_gui_v2.py#XmpGuiTests.test_raw_dialog_shows_full_text_without_modifying_source_file [tests/test_xmp_gui_v2.py:L102-L108]
- tests/test_xmp_gui_v2.py#XmpGuiTests.setUp [tests/test_xmp_gui_v2.py:L27-L36] --calls (inferred)--> tests/support.py#temporary_test_directory [tests/support.py:L17-L21]
- tests/test_xmp_gui_v2.py#XmpGuiTests.test_explorer_button_appears_only_after_explicit_metadata_result [tests/test_xmp_gui_v2.py:L41-L62] --calls (inferred)--> src/archivia/gui_explorer.py#ExplorerPanel [src/archivia/gui_explorer.py:L185-L833]
- tests/test_xmp_gui_v2.py#XmpGuiTests.test_explorer_button_appears_only_after_explicit_metadata_result [tests/test_xmp_gui_v2.py:L41-L62] --calls (inferred)--> src/archivia/gui_explorer.py#ExplorerPanel._apply_metadata [src/archivia/gui_explorer.py:L735-L758]
- tests/test_xmp_gui_v2.py#XmpGuiTests.test_explorer_button_appears_only_after_explicit_metadata_result [tests/test_xmp_gui_v2.py:L41-L62] --calls (inferred)--> src/archivia/gui_explorer.py#ExplorerPanel.set_active_folder [src/archivia/gui_explorer.py:L361-L391]
- tests/test_xmp_gui_v2.py#XmpGuiTests.test_fullscreen_viewer_resets_raw_on_next_file [tests/test_xmp_gui_v2.py:L64-L84] --calls (inferred)--> src/archivia/gui_viewer.py#FilePreviewDialog [src/archivia/gui_viewer.py:L206-L555]
- tests/test_xmp_gui_v2.py#XmpGuiTests.test_fullscreen_viewer_resets_raw_on_next_file [tests/test_xmp_gui_v2.py:L64-L84] --calls (inferred)--> src/archivia/gui_viewer.py#FilePreviewDialog._metadata_loaded_result [src/archivia/gui_viewer.py:L534-L549]
- tests/test_xmp_gui_v2.py#XmpGuiTests.test_fullscreen_viewer_resets_raw_on_next_file [tests/test_xmp_gui_v2.py:L64-L84] --calls (inferred)--> src/archivia/gui_viewer.py#FilePreviewDialog._next_file [src/archivia/gui_viewer.py:L397-L398]
- tests/test_xmp_gui_v2.py#XmpGuiTests.test_fullscreen_viewer_resets_raw_on_next_file [tests/test_xmp_gui_v2.py:L64-L84] --calls (inferred)--> src/archivia/gui_viewer.py#FilePreviewDialog.reject [src/archivia/gui_viewer.py:L551-L555]
- tests/test_xmp_gui_v2.py#XmpGuiTests.test_raw_dialog_displays_complete_exif_bytes_instead_of_hex_preview [tests/test_xmp_gui_v2.py:L86-L100] --calls (inferred)--> src/archivia/gui_metadata_raw.py#RawMetadataDialog [src/archivia/gui_metadata_raw.py:L30-L65]
- tests/test_xmp_gui_v2.py#XmpGuiTests.test_raw_dialog_displays_complete_exif_bytes_instead_of_hex_preview [tests/test_xmp_gui_v2.py:L86-L100] --calls (inferred)--> src/archivia/gui_metadata_raw.py#_raw_section_text [src/archivia/gui_metadata_raw.py:L12-L27]
- tests/test_xmp_gui_v2.py#XmpGuiTests.test_raw_dialog_shows_full_text_without_modifying_source_file [tests/test_xmp_gui_v2.py:L102-L108] --calls (inferred)--> src/archivia/gui_metadata_raw.py#RawMetadataDialog [src/archivia/gui_metadata_raw.py:L30-L65]

## Relações de entrada

- tests/test_xmp_gui_v2.py [tests/test_xmp_gui_v2.py:L1-L113] --contains (extracted)--> tests/test_xmp_gui_v2.py#XmpGuiTests [tests/test_xmp_gui_v2.py:L22-L108]
- tests/test_xmp_gui_v2.py#XmpGuiTests [tests/test_xmp_gui_v2.py:L22-L108] --contains (extracted)--> tests/test_xmp_gui_v2.py#XmpGuiTests.setUp [tests/test_xmp_gui_v2.py:L27-L36]
- tests/test_xmp_gui_v2.py#XmpGuiTests [tests/test_xmp_gui_v2.py:L22-L108] --contains (extracted)--> tests/test_xmp_gui_v2.py#XmpGuiTests.setUpClass [tests/test_xmp_gui_v2.py:L24-L25]
- tests/test_xmp_gui_v2.py#XmpGuiTests [tests/test_xmp_gui_v2.py:L22-L108] --contains (extracted)--> tests/test_xmp_gui_v2.py#XmpGuiTests.tearDown [tests/test_xmp_gui_v2.py:L38-L39]
- tests/test_xmp_gui_v2.py#XmpGuiTests [tests/test_xmp_gui_v2.py:L22-L108] --contains (extracted)--> tests/test_xmp_gui_v2.py#XmpGuiTests.test_explorer_button_appears_only_after_explicit_metadata_result [tests/test_xmp_gui_v2.py:L41-L62]
- tests/test_xmp_gui_v2.py#XmpGuiTests [tests/test_xmp_gui_v2.py:L22-L108] --contains (extracted)--> tests/test_xmp_gui_v2.py#XmpGuiTests.test_fullscreen_viewer_resets_raw_on_next_file [tests/test_xmp_gui_v2.py:L64-L84]
- tests/test_xmp_gui_v2.py#XmpGuiTests [tests/test_xmp_gui_v2.py:L22-L108] --contains (extracted)--> tests/test_xmp_gui_v2.py#XmpGuiTests.test_raw_dialog_displays_complete_exif_bytes_instead_of_hex_preview [tests/test_xmp_gui_v2.py:L86-L100]
- tests/test_xmp_gui_v2.py#XmpGuiTests [tests/test_xmp_gui_v2.py:L22-L108] --contains (extracted)--> tests/test_xmp_gui_v2.py#XmpGuiTests.test_raw_dialog_shows_full_text_without_modifying_source_file [tests/test_xmp_gui_v2.py:L102-L108]
