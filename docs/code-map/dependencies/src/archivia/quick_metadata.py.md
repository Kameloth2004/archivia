# src/archivia/quick_metadata.py

## Símbolos

- src/archivia/quick_metadata.py [src/archivia/quick_metadata.py:L1-L24]
- src/archivia/quick_metadata.py#MetadataTask [src/archivia/quick_metadata.py:L9-L23]
- src/archivia/quick_metadata.py#MetadataTask.__init__ [src/archivia/quick_metadata.py:L10-L12]
- src/archivia/quick_metadata.py#MetadataTask.run [src/archivia/quick_metadata.py:L14-L23]

## Relações de saída

- src/archivia/quick_metadata.py [src/archivia/quick_metadata.py:L1-L24] --contains (extracted)--> src/archivia/quick_metadata.py#MetadataTask [src/archivia/quick_metadata.py:L9-L23]
- src/archivia/quick_metadata.py [src/archivia/quick_metadata.py:L1-L24] --imports (extracted)--> .metadata [referência não resolvida]
- src/archivia/quick_metadata.py [src/archivia/quick_metadata.py:L1-L24] --imports (extracted)--> .metadata.reader [referência não resolvida]
- src/archivia/quick_metadata.py [src/archivia/quick_metadata.py:L1-L24] --imports (extracted)--> .quick_thumbnails [referência não resolvida]
- src/archivia/quick_metadata.py [src/archivia/quick_metadata.py:L1-L24] --imports (extracted)--> PySide6.QtCore [referência não resolvida]
- src/archivia/quick_metadata.py#MetadataTask [src/archivia/quick_metadata.py:L9-L23] --contains (extracted)--> src/archivia/quick_metadata.py#MetadataTask.__init__ [src/archivia/quick_metadata.py:L10-L12]
- src/archivia/quick_metadata.py#MetadataTask [src/archivia/quick_metadata.py:L9-L23] --contains (extracted)--> src/archivia/quick_metadata.py#MetadataTask.run [src/archivia/quick_metadata.py:L14-L23]
- src/archivia/quick_metadata.py#MetadataTask [src/archivia/quick_metadata.py:L9-L23] --extends (inferred)--> QRunnable [referência não resolvida]
- src/archivia/quick_metadata.py#MetadataTask.run [src/archivia/quick_metadata.py:L14-L23] --calls (inferred)--> src/archivia/metadata/reader.py#format_metadata_report [src/archivia/metadata/reader.py:L307-L326]
- src/archivia/quick_metadata.py#MetadataTask.run [src/archivia/quick_metadata.py:L14-L23] --calls (inferred)--> src/archivia/metadata/reader.py#read_file_metadata [src/archivia/metadata/reader.py:L188-L277]
- src/archivia/quick_metadata.py#MetadataTask.run [src/archivia/quick_metadata.py:L14-L23] --calls (inferred)--> src/archivia/quick_thumbnails.py#valid_item [src/archivia/quick_thumbnails.py:L24-L36]

## Relações de entrada

- src/archivia/quick_catalog.py#QuickCatalog.readMetadata [src/archivia/quick_catalog.py:L180-L191] --calls (inferred)--> src/archivia/quick_metadata.py#MetadataTask [src/archivia/quick_metadata.py:L9-L23]
- src/archivia/quick_metadata.py [src/archivia/quick_metadata.py:L1-L24] --contains (extracted)--> src/archivia/quick_metadata.py#MetadataTask [src/archivia/quick_metadata.py:L9-L23]
- src/archivia/quick_metadata.py#MetadataTask [src/archivia/quick_metadata.py:L9-L23] --contains (extracted)--> src/archivia/quick_metadata.py#MetadataTask.__init__ [src/archivia/quick_metadata.py:L10-L12]
- src/archivia/quick_metadata.py#MetadataTask [src/archivia/quick_metadata.py:L9-L23] --contains (extracted)--> src/archivia/quick_metadata.py#MetadataTask.run [src/archivia/quick_metadata.py:L14-L23]
