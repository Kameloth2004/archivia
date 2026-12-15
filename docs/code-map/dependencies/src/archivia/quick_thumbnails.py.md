# src/archivia/quick_thumbnails.py

## Símbolos

- src/archivia/quick_thumbnails.py [src/archivia/quick_thumbnails.py:L1-L57]
- src/archivia/quick_thumbnails.py#QuickThumbnails [src/archivia/quick_thumbnails.py:L21-L56]
- src/archivia/quick_thumbnails.py#QuickThumbnails.__init__ [src/archivia/quick_thumbnails.py:L22-L25]
- src/archivia/quick_thumbnails.py#QuickThumbnails.replace [src/archivia/quick_thumbnails.py:L27-L29]
- src/archivia/quick_thumbnails.py#QuickThumbnails.requestImage [src/archivia/quick_thumbnails.py:L31-L56]

## Relações de saída

- src/archivia/quick_thumbnails.py [src/archivia/quick_thumbnails.py:L1-L57] --contains (extracted)--> src/archivia/quick_thumbnails.py#QuickThumbnails [src/archivia/quick_thumbnails.py:L21-L56]
- src/archivia/quick_thumbnails.py [src/archivia/quick_thumbnails.py:L1-L57] --imports (extracted)--> .explorer_paths [referência não resolvida]
- src/archivia/quick_thumbnails.py [src/archivia/quick_thumbnails.py:L1-L57] --imports (extracted)--> .file_identity [referência não resolvida]
- src/archivia/quick_thumbnails.py [src/archivia/quick_thumbnails.py:L1-L57] --imports (extracted)--> .image_decode [referência não resolvida]
- src/archivia/quick_thumbnails.py [src/archivia/quick_thumbnails.py:L1-L57] --imports (extracted)--> PySide6.QtCore [referência não resolvida]
- src/archivia/quick_thumbnails.py [src/archivia/quick_thumbnails.py:L1-L57] --imports (extracted)--> PySide6.QtGui [referência não resolvida]
- src/archivia/quick_thumbnails.py [src/archivia/quick_thumbnails.py:L1-L57] --imports (extracted)--> PySide6.QtQuick [referência não resolvida]
- src/archivia/quick_thumbnails.py [src/archivia/quick_thumbnails.py:L1-L57] --imports (extracted)--> pathlib [referência não resolvida]
- src/archivia/quick_thumbnails.py [src/archivia/quick_thumbnails.py:L1-L57] --imports (extracted)--> threading [referência não resolvida]
- src/archivia/quick_thumbnails.py#QuickThumbnails [src/archivia/quick_thumbnails.py:L21-L56] --contains (extracted)--> src/archivia/quick_thumbnails.py#QuickThumbnails.__init__ [src/archivia/quick_thumbnails.py:L22-L25]
- src/archivia/quick_thumbnails.py#QuickThumbnails [src/archivia/quick_thumbnails.py:L21-L56] --contains (extracted)--> src/archivia/quick_thumbnails.py#QuickThumbnails.replace [src/archivia/quick_thumbnails.py:L27-L29]
- src/archivia/quick_thumbnails.py#QuickThumbnails [src/archivia/quick_thumbnails.py:L21-L56] --contains (extracted)--> src/archivia/quick_thumbnails.py#QuickThumbnails.requestImage [src/archivia/quick_thumbnails.py:L31-L56]
- src/archivia/quick_thumbnails.py#QuickThumbnails [src/archivia/quick_thumbnails.py:L21-L56] --extends (inferred)--> QQuickImageProvider [referência não resolvida]
- src/archivia/quick_thumbnails.py#QuickThumbnails.requestImage [src/archivia/quick_thumbnails.py:L31-L56] --calls (inferred)--> src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L11-L35]
- src/archivia/quick_thumbnails.py#QuickThumbnails.requestImage [src/archivia/quick_thumbnails.py:L31-L56] --calls (inferred)--> src/archivia/file_identity.py#file_identity [src/archivia/file_identity.py:L11-L13]
- src/archivia/quick_thumbnails.py#QuickThumbnails.requestImage [src/archivia/quick_thumbnails.py:L31-L56] --calls (inferred)--> src/archivia/image_decode.py#decode_preview [src/archivia/image_decode.py:L15-L45]

## Relações de entrada

- src/archivia/quick.py#create_engine [src/archivia/quick.py:L8-L36] --calls (inferred)--> src/archivia/quick_thumbnails.py#QuickThumbnails [src/archivia/quick_thumbnails.py:L21-L56]
- src/archivia/quick_thumbnails.py [src/archivia/quick_thumbnails.py:L1-L57] --contains (extracted)--> src/archivia/quick_thumbnails.py#QuickThumbnails [src/archivia/quick_thumbnails.py:L21-L56]
- src/archivia/quick_thumbnails.py#QuickThumbnails [src/archivia/quick_thumbnails.py:L21-L56] --contains (extracted)--> src/archivia/quick_thumbnails.py#QuickThumbnails.__init__ [src/archivia/quick_thumbnails.py:L22-L25]
- src/archivia/quick_thumbnails.py#QuickThumbnails [src/archivia/quick_thumbnails.py:L21-L56] --contains (extracted)--> src/archivia/quick_thumbnails.py#QuickThumbnails.replace [src/archivia/quick_thumbnails.py:L27-L29]
- src/archivia/quick_thumbnails.py#QuickThumbnails [src/archivia/quick_thumbnails.py:L21-L56] --contains (extracted)--> src/archivia/quick_thumbnails.py#QuickThumbnails.requestImage [src/archivia/quick_thumbnails.py:L31-L56]
