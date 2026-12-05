# src/archivia/gui_metadata_raw.py

## Símbolos

- src/archivia/gui_metadata_raw.py [src/archivia/gui_metadata_raw.py:L1-L66]
- src/archivia/gui_metadata_raw.py#RawMetadataDialog [src/archivia/gui_metadata_raw.py:L30-L65]
- src/archivia/gui_metadata_raw.py#RawMetadataDialog.__init__ [src/archivia/gui_metadata_raw.py:L33-L59]
- src/archivia/gui_metadata_raw.py#RawMetadataDialog._copy [src/archivia/gui_metadata_raw.py:L61-L65]
- src/archivia/gui_metadata_raw.py#_raw_section_text [src/archivia/gui_metadata_raw.py:L12-L27]

## Relações de saída

- src/archivia/gui_metadata_raw.py [src/archivia/gui_metadata_raw.py:L1-L66] --contains (extracted)--> src/archivia/gui_metadata_raw.py#RawMetadataDialog [src/archivia/gui_metadata_raw.py:L30-L65]
- src/archivia/gui_metadata_raw.py [src/archivia/gui_metadata_raw.py:L1-L66] --contains (extracted)--> src/archivia/gui_metadata_raw.py#_raw_section_text [src/archivia/gui_metadata_raw.py:L12-L27]
- src/archivia/gui_metadata_raw.py [src/archivia/gui_metadata_raw.py:L1-L66] --imports (extracted)--> PySide6.QtWidgets [referência não resolvida]
- src/archivia/gui_metadata_raw.py#RawMetadataDialog [src/archivia/gui_metadata_raw.py:L30-L65] --contains (extracted)--> src/archivia/gui_metadata_raw.py#RawMetadataDialog.__init__ [src/archivia/gui_metadata_raw.py:L33-L59]
- src/archivia/gui_metadata_raw.py#RawMetadataDialog [src/archivia/gui_metadata_raw.py:L30-L65] --contains (extracted)--> src/archivia/gui_metadata_raw.py#RawMetadataDialog._copy [src/archivia/gui_metadata_raw.py:L61-L65]
- src/archivia/gui_metadata_raw.py#RawMetadataDialog [src/archivia/gui_metadata_raw.py:L30-L65] --extends (inferred)--> QDialog [referência não resolvida]
- src/archivia/gui_metadata_raw.py#RawMetadataDialog.__init__ [src/archivia/gui_metadata_raw.py:L33-L59] --calls (extracted)--> src/archivia/gui_metadata_raw.py#_raw_section_text [src/archivia/gui_metadata_raw.py:L12-L27]

## Relações de entrada

- src/archivia/gui_explorer.py#ExplorerPanel._show_raw_metadata [src/archivia/gui_explorer.py:L703-L705] --calls (inferred)--> src/archivia/gui_metadata_raw.py#RawMetadataDialog [src/archivia/gui_metadata_raw.py:L30-L65]
- src/archivia/gui_metadata_raw.py [src/archivia/gui_metadata_raw.py:L1-L66] --contains (extracted)--> src/archivia/gui_metadata_raw.py#RawMetadataDialog [src/archivia/gui_metadata_raw.py:L30-L65]
- src/archivia/gui_metadata_raw.py [src/archivia/gui_metadata_raw.py:L1-L66] --contains (extracted)--> src/archivia/gui_metadata_raw.py#_raw_section_text [src/archivia/gui_metadata_raw.py:L12-L27]
- src/archivia/gui_metadata_raw.py#RawMetadataDialog [src/archivia/gui_metadata_raw.py:L30-L65] --contains (extracted)--> src/archivia/gui_metadata_raw.py#RawMetadataDialog.__init__ [src/archivia/gui_metadata_raw.py:L33-L59]
- src/archivia/gui_metadata_raw.py#RawMetadataDialog [src/archivia/gui_metadata_raw.py:L30-L65] --contains (extracted)--> src/archivia/gui_metadata_raw.py#RawMetadataDialog._copy [src/archivia/gui_metadata_raw.py:L61-L65]
- src/archivia/gui_metadata_raw.py#RawMetadataDialog.__init__ [src/archivia/gui_metadata_raw.py:L33-L59] --calls (extracted)--> src/archivia/gui_metadata_raw.py#_raw_section_text [src/archivia/gui_metadata_raw.py:L12-L27]
- src/archivia/gui_viewer.py#FilePreviewDialog._show_raw_metadata [src/archivia/gui_viewer.py:L514-L516] --calls (inferred)--> src/archivia/gui_metadata_raw.py#RawMetadataDialog [src/archivia/gui_metadata_raw.py:L30-L65]
- tests/test_xmp_gui_v2.py#XmpGuiTests.test_raw_dialog_displays_complete_exif_bytes_instead_of_hex_preview [tests/test_xmp_gui_v2.py:L86-L100] --calls (inferred)--> src/archivia/gui_metadata_raw.py#RawMetadataDialog [src/archivia/gui_metadata_raw.py:L30-L65]
- tests/test_xmp_gui_v2.py#XmpGuiTests.test_raw_dialog_displays_complete_exif_bytes_instead_of_hex_preview [tests/test_xmp_gui_v2.py:L86-L100] --calls (inferred)--> src/archivia/gui_metadata_raw.py#_raw_section_text [src/archivia/gui_metadata_raw.py:L12-L27]
- tests/test_xmp_gui_v2.py#XmpGuiTests.test_raw_dialog_shows_full_text_without_modifying_source_file [tests/test_xmp_gui_v2.py:L102-L108] --calls (inferred)--> src/archivia/gui_metadata_raw.py#RawMetadataDialog [src/archivia/gui_metadata_raw.py:L30-L65]
