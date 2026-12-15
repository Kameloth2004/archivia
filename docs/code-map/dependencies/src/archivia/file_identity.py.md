# src/archivia/file_identity.py

## Símbolos

- src/archivia/file_identity.py [src/archivia/file_identity.py:L1-L14]
- src/archivia/file_identity.py#file_identity [src/archivia/file_identity.py:L11-L13]

## Relações de saída

- src/archivia/file_identity.py [src/archivia/file_identity.py:L1-L14] --contains (extracted)--> src/archivia/file_identity.py#file_identity [src/archivia/file_identity.py:L11-L13]
- src/archivia/file_identity.py [src/archivia/file_identity.py:L1-L14] --imports (extracted)--> os [referência não resolvida]

## Relações de entrada

- src/archivia/file_identity.py [src/archivia/file_identity.py:L1-L14] --contains (extracted)--> src/archivia/file_identity.py#file_identity [src/archivia/file_identity.py:L11-L13]
- src/archivia/manual_copy.py#_digest [src/archivia/manual_copy.py:L27-L48] --calls (inferred)--> src/archivia/file_identity.py#file_identity [src/archivia/file_identity.py:L11-L13]
- src/archivia/manual_copy.py#copy_manual_image_verified [src/archivia/manual_copy.py:L87-L177] --calls (inferred)--> src/archivia/file_identity.py#file_identity [src/archivia/file_identity.py:L11-L13]
- src/archivia/manual_pilot.py#_read_hash [src/archivia/manual_pilot.py:L37-L56] --calls (inferred)--> src/archivia/file_identity.py#file_identity [src/archivia/file_identity.py:L11-L13]
- src/archivia/manual_pilot.py#prepare_manual_copy [src/archivia/manual_pilot.py:L105-L194] --calls (inferred)--> src/archivia/file_identity.py#file_identity [src/archivia/file_identity.py:L11-L13]
- src/archivia/move_pipeline.py#_digest [src/archivia/move_pipeline.py:L41-L60] --calls (inferred)--> src/archivia/file_identity.py#file_identity [src/archivia/file_identity.py:L11-L13]
- src/archivia/move_pipeline.py#move_verified_test_file [src/archivia/move_pipeline.py:L107-L215] --calls (inferred)--> src/archivia/file_identity.py#file_identity [src/archivia/file_identity.py:L11-L13]
- src/archivia/quick_catalog.py#read_folder [src/archivia/quick_catalog.py:L42-L87] --calls (inferred)--> src/archivia/file_identity.py#file_identity [src/archivia/file_identity.py:L11-L13]
- src/archivia/quick_thumbnails.py#QuickThumbnails.requestImage [src/archivia/quick_thumbnails.py:L31-L56] --calls (inferred)--> src/archivia/file_identity.py#file_identity [src/archivia/file_identity.py:L11-L13]
- tests/test_file_identity.py#FileIdentityAndRecursionTests.test_identity_matches_previous_contract [tests/test_file_identity.py:L15-L24] --calls (inferred)--> src/archivia/file_identity.py#file_identity [src/archivia/file_identity.py:L11-L13]
