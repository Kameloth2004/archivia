# src/archivia/manual_copy.py

## Símbolos

- src/archivia/manual_copy.py [src/archivia/manual_copy.py:L1-L178]
- src/archivia/manual_copy.py#_digest [src/archivia/manual_copy.py:L27-L48]
- src/archivia/manual_copy.py#_record [src/archivia/manual_copy.py:L51-L59]
- src/archivia/manual_copy.py#copy_manual_image_verified [src/archivia/manual_copy.py:L87-L177]
- src/archivia/manual_copy.py#preview_manual_image_copy [src/archivia/manual_copy.py:L62-L84]

## Relações de saída

- src/archivia/manual_copy.py [src/archivia/manual_copy.py:L1-L178] --contains (extracted)--> src/archivia/manual_copy.py#_digest [src/archivia/manual_copy.py:L27-L48]
- src/archivia/manual_copy.py [src/archivia/manual_copy.py:L1-L178] --contains (extracted)--> src/archivia/manual_copy.py#_record [src/archivia/manual_copy.py:L51-L59]
- src/archivia/manual_copy.py [src/archivia/manual_copy.py:L1-L178] --contains (extracted)--> src/archivia/manual_copy.py#copy_manual_image_verified [src/archivia/manual_copy.py:L87-L177]
- src/archivia/manual_copy.py [src/archivia/manual_copy.py:L1-L178] --contains (extracted)--> src/archivia/manual_copy.py#preview_manual_image_copy [src/archivia/manual_copy.py:L62-L84]
- src/archivia/manual_copy.py [src/archivia/manual_copy.py:L1-L178] --imports (extracted)--> .executor [referência não resolvida]
- src/archivia/manual_copy.py [src/archivia/manual_copy.py:L1-L178] --imports (extracted)--> .file_identity [referência não resolvida]
- src/archivia/manual_copy.py [src/archivia/manual_copy.py:L1-L178] --imports (extracted)--> datetime [referência não resolvida]
- src/archivia/manual_copy.py [src/archivia/manual_copy.py:L1-L178] --imports (extracted)--> hashlib [referência não resolvida]
- src/archivia/manual_copy.py [src/archivia/manual_copy.py:L1-L178] --imports (extracted)--> json [referência não resolvida]
- src/archivia/manual_copy.py [src/archivia/manual_copy.py:L1-L178] --imports (extracted)--> os [referência não resolvida]
- src/archivia/manual_copy.py [src/archivia/manual_copy.py:L1-L178] --imports (extracted)--> pathlib [referência não resolvida]
- src/archivia/manual_copy.py [src/archivia/manual_copy.py:L1-L178] --imports (extracted)--> stat [referência não resolvida]
- src/archivia/manual_copy.py [src/archivia/manual_copy.py:L1-L178] --imports (extracted)--> tempfile [referência não resolvida]
- src/archivia/manual_copy.py [src/archivia/manual_copy.py:L1-L178] --imports (extracted)--> typing [referência não resolvida]
- src/archivia/manual_copy.py [src/archivia/manual_copy.py:L1-L178] --imports (extracted)--> uuid [referência não resolvida]
- src/archivia/manual_copy.py#_digest [src/archivia/manual_copy.py:L27-L48] --calls (inferred)--> src/archivia/file_identity.py#file_identity [src/archivia/file_identity.py:L11-L13]
- src/archivia/manual_copy.py#copy_manual_image_verified [src/archivia/manual_copy.py:L87-L177] --calls (extracted)--> src/archivia/manual_copy.py#_digest [src/archivia/manual_copy.py:L27-L48]
- src/archivia/manual_copy.py#copy_manual_image_verified [src/archivia/manual_copy.py:L87-L177] --calls (extracted)--> src/archivia/manual_copy.py#_record [src/archivia/manual_copy.py:L51-L59]
- src/archivia/manual_copy.py#copy_manual_image_verified [src/archivia/manual_copy.py:L87-L177] --calls (extracted)--> src/archivia/manual_copy.py#preview_manual_image_copy [src/archivia/manual_copy.py:L62-L84]
- src/archivia/manual_copy.py#copy_manual_image_verified [src/archivia/manual_copy.py:L87-L177] --calls (inferred)--> src/archivia/executor.py#_safe_path [src/archivia/executor.py:L23-L31]
- src/archivia/manual_copy.py#copy_manual_image_verified [src/archivia/manual_copy.py:L87-L177] --calls (inferred)--> src/archivia/file_identity.py#file_identity [src/archivia/file_identity.py:L11-L13]
- src/archivia/manual_copy.py#preview_manual_image_copy [src/archivia/manual_copy.py:L62-L84] --calls (inferred)--> src/archivia/executor.py#_safe_path [src/archivia/executor.py:L23-L31]

## Relações de entrada

- src/archivia/gui.py#ArchivIAWindow._manual_copy_image [src/archivia/gui.py:L1589-L1631] --calls (inferred)--> src/archivia/manual_copy.py#preview_manual_image_copy [src/archivia/manual_copy.py:L62-L84]
- src/archivia/gui_worker.py#QueryWorker.run [src/archivia/gui_worker.py:L81-L210] --calls (inferred)--> src/archivia/manual_copy.py#copy_manual_image_verified [src/archivia/manual_copy.py:L87-L177]
- src/archivia/manual_copy.py [src/archivia/manual_copy.py:L1-L178] --contains (extracted)--> src/archivia/manual_copy.py#_digest [src/archivia/manual_copy.py:L27-L48]
- src/archivia/manual_copy.py [src/archivia/manual_copy.py:L1-L178] --contains (extracted)--> src/archivia/manual_copy.py#_record [src/archivia/manual_copy.py:L51-L59]
- src/archivia/manual_copy.py [src/archivia/manual_copy.py:L1-L178] --contains (extracted)--> src/archivia/manual_copy.py#copy_manual_image_verified [src/archivia/manual_copy.py:L87-L177]
- src/archivia/manual_copy.py [src/archivia/manual_copy.py:L1-L178] --contains (extracted)--> src/archivia/manual_copy.py#preview_manual_image_copy [src/archivia/manual_copy.py:L62-L84]
- src/archivia/manual_copy.py#copy_manual_image_verified [src/archivia/manual_copy.py:L87-L177] --calls (extracted)--> src/archivia/manual_copy.py#_digest [src/archivia/manual_copy.py:L27-L48]
- src/archivia/manual_copy.py#copy_manual_image_verified [src/archivia/manual_copy.py:L87-L177] --calls (extracted)--> src/archivia/manual_copy.py#_record [src/archivia/manual_copy.py:L51-L59]
- src/archivia/manual_copy.py#copy_manual_image_verified [src/archivia/manual_copy.py:L87-L177] --calls (extracted)--> src/archivia/manual_copy.py#preview_manual_image_copy [src/archivia/manual_copy.py:L62-L84]
- tests/test_manual_copy.py#ManualCopyTests.approve [tests/test_manual_copy.py:L23-L28] --calls (inferred)--> src/archivia/manual_copy.py#preview_manual_image_copy [src/archivia/manual_copy.py:L62-L84]
- tests/test_manual_copy.py#ManualCopyTests.test_collision_case_insensitive_is_rejected [tests/test_manual_copy.py:L96-L102] --calls (inferred)--> src/archivia/manual_copy.py#preview_manual_image_copy [src/archivia/manual_copy.py:L62-L84]
- tests/test_manual_copy.py#ManualCopyTests.test_copies_one_image_with_hash_and_preserves_original [tests/test_manual_copy.py:L30-L42] --calls (inferred)--> src/archivia/manual_copy.py#copy_manual_image_verified [src/archivia/manual_copy.py:L87-L177]
- tests/test_manual_copy.py#ManualCopyTests.test_copy_failure_does_not_delete_source [tests/test_manual_copy.py:L78-L94] --calls (inferred)--> src/archivia/manual_copy.py#copy_manual_image_verified [src/archivia/manual_copy.py:L87-L177]
- tests/test_manual_copy.py#ManualCopyTests.test_refuses_existing_target_without_replacing [tests/test_manual_copy.py:L55-L63] --calls (inferred)--> src/archivia/manual_copy.py#preview_manual_image_copy [src/archivia/manual_copy.py:L62-L84]
- tests/test_manual_copy.py#ManualCopyTests.test_rejects_same_source_destination_directory [tests/test_manual_copy.py:L72-L76] --calls (inferred)--> src/archivia/manual_copy.py#preview_manual_image_copy [src/archivia/manual_copy.py:L62-L84]
- tests/test_manual_copy.py#ManualCopyTests.test_rejects_unsupported_extension [tests/test_manual_copy.py:L65-L70] --calls (inferred)--> src/archivia/manual_copy.py#preview_manual_image_copy [src/archivia/manual_copy.py:L62-L84]
- tests/test_manual_copy.py#ManualCopyTests.test_requires_exact_approved_paths [tests/test_manual_copy.py:L44-L53] --calls (inferred)--> src/archivia/manual_copy.py#copy_manual_image_verified [src/archivia/manual_copy.py:L87-L177]
