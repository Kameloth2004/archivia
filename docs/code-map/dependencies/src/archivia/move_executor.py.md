# src/archivia/move_executor.py

## Símbolos

- src/archivia/move_executor.py [src/archivia/move_executor.py:L1-L283]
- src/archivia/move_executor.py#MoveSkippedError [src/archivia/move_executor.py:L28-L33]
- src/archivia/move_executor.py#move_one_approved [src/archivia/move_executor.py:L83-L282]
- src/archivia/move_executor.py#preview_conflict_move [src/archivia/move_executor.py:L37-L80]

## Relações de saída

- src/archivia/move_executor.py [src/archivia/move_executor.py:L1-L283] --contains (extracted)--> src/archivia/move_executor.py#MoveSkippedError [src/archivia/move_executor.py:L28-L33]
- src/archivia/move_executor.py [src/archivia/move_executor.py:L1-L283] --contains (extracted)--> src/archivia/move_executor.py#move_one_approved [src/archivia/move_executor.py:L83-L282]
- src/archivia/move_executor.py [src/archivia/move_executor.py:L1-L283] --contains (extracted)--> src/archivia/move_executor.py#preview_conflict_move [src/archivia/move_executor.py:L37-L80]
- src/archivia/move_executor.py [src/archivia/move_executor.py:L1-L283] --imports (extracted)--> .catalog [referência não resolvida]
- src/archivia/move_executor.py [src/archivia/move_executor.py:L1-L283] --imports (extracted)--> .conflict_hash [referência não resolvida]
- src/archivia/move_executor.py [src/archivia/move_executor.py:L1-L283] --imports (extracted)--> .conflict_report [referência não resolvida]
- src/archivia/move_executor.py [src/archivia/move_executor.py:L1-L283] --imports (extracted)--> .duplicates [referência não resolvida]
- src/archivia/move_executor.py [src/archivia/move_executor.py:L1-L283] --imports (extracted)--> contextlib [referência não resolvida]
- src/archivia/move_executor.py [src/archivia/move_executor.py:L1-L283] --imports (extracted)--> datetime [referência não resolvida]
- src/archivia/move_executor.py [src/archivia/move_executor.py:L1-L283] --imports (extracted)--> hashlib [referência não resolvida]
- src/archivia/move_executor.py [src/archivia/move_executor.py:L1-L283] --imports (extracted)--> os [referência não resolvida]
- src/archivia/move_executor.py [src/archivia/move_executor.py:L1-L283] --imports (extracted)--> pathlib [referência não resolvida]
- src/archivia/move_executor.py [src/archivia/move_executor.py:L1-L283] --imports (extracted)--> sqlite3 [referência não resolvida]
- src/archivia/move_executor.py [src/archivia/move_executor.py:L1-L283] --imports (extracted)--> tempfile [referência não resolvida]
- src/archivia/move_executor.py [src/archivia/move_executor.py:L1-L283] --imports (extracted)--> typing [referência não resolvida]
- src/archivia/move_executor.py#MoveSkippedError [src/archivia/move_executor.py:L28-L33] --extends (inferred)--> ValueError [referência não resolvida]
- src/archivia/move_executor.py#move_one_approved [src/archivia/move_executor.py:L83-L282] --calls (extracted)--> src/archivia/move_executor.py#MoveSkippedError [src/archivia/move_executor.py:L28-L33]
- src/archivia/move_executor.py#move_one_approved [src/archivia/move_executor.py:L83-L282] --calls (extracted)--> src/archivia/move_executor.py#preview_conflict_move [src/archivia/move_executor.py:L37-L80]
- src/archivia/move_executor.py#move_one_approved [src/archivia/move_executor.py:L83-L282] --calls (inferred)--> src/archivia/duplicates.py#_candidate_path [src/archivia/duplicates.py:L30-L42]
- src/archivia/move_executor.py#move_one_approved [src/archivia/move_executor.py:L83-L282] --calls (inferred)--> src/archivia/duplicates.py#_is_symlink_component [src/archivia/duplicates.py:L23-L27]
- src/archivia/move_executor.py#move_one_approved [src/archivia/move_executor.py:L83-L282] --calls (inferred)--> src/archivia/duplicates.py#_sha256_checked [src/archivia/duplicates.py:L45-L76]
- src/archivia/move_executor.py#preview_conflict_move [src/archivia/move_executor.py:L37-L80] --calls (inferred)--> src/archivia/conflict_hash.py#verify_plan_conflict [src/archivia/conflict_hash.py:L14-L101]
- src/archivia/move_executor.py#preview_conflict_move [src/archivia/move_executor.py:L37-L80] --calls (inferred)--> src/archivia/conflict_report.py#_suggest_unused_name [src/archivia/conflict_report.py:L14-L22]
- src/archivia/move_executor.py#preview_conflict_move [src/archivia/move_executor.py:L37-L80] --calls (inferred)--> src/archivia/duplicates.py#_is_symlink_component [src/archivia/duplicates.py:L23-L27]

## Relações de entrada

- src/archivia/batch_move.py#move_batch_approved [src/archivia/batch_move.py:L17-L84] --calls (inferred)--> src/archivia/move_executor.py#move_one_approved [src/archivia/move_executor.py:L83-L282]
- src/archivia/gui.py#ArchivIAWindow._approve_conflict_move [src/archivia/gui.py:L1883-L1955] --calls (inferred)--> src/archivia/move_executor.py#preview_conflict_move [src/archivia/move_executor.py:L37-L80]
- src/archivia/gui_worker.py#QueryWorker.run [src/archivia/gui_worker.py:L81-L210] --calls (inferred)--> src/archivia/move_executor.py#move_one_approved [src/archivia/move_executor.py:L83-L282]
- src/archivia/move_executor.py [src/archivia/move_executor.py:L1-L283] --contains (extracted)--> src/archivia/move_executor.py#MoveSkippedError [src/archivia/move_executor.py:L28-L33]
- src/archivia/move_executor.py [src/archivia/move_executor.py:L1-L283] --contains (extracted)--> src/archivia/move_executor.py#move_one_approved [src/archivia/move_executor.py:L83-L282]
- src/archivia/move_executor.py [src/archivia/move_executor.py:L1-L283] --contains (extracted)--> src/archivia/move_executor.py#preview_conflict_move [src/archivia/move_executor.py:L37-L80]
- src/archivia/move_executor.py#move_one_approved [src/archivia/move_executor.py:L83-L282] --calls (extracted)--> src/archivia/move_executor.py#MoveSkippedError [src/archivia/move_executor.py:L28-L33]
- src/archivia/move_executor.py#move_one_approved [src/archivia/move_executor.py:L83-L282] --calls (extracted)--> src/archivia/move_executor.py#preview_conflict_move [src/archivia/move_executor.py:L37-L80]
- src/archivia/queue_move.py#move_queue_approved [src/archivia/queue_move.py:L17-L94] --calls (inferred)--> src/archivia/move_executor.py#move_one_approved [src/archivia/move_executor.py:L83-L282]
- tests/test_conflict_move.py#ConflictMoveTests.move [tests/test_conflict_move.py:L44-L49] --calls (inferred)--> src/archivia/move_executor.py#move_one_approved [src/archivia/move_executor.py:L83-L282]
- tests/test_conflict_move.py#ConflictMoveTests.preview [tests/test_conflict_move.py:L38-L42] --calls (inferred)--> src/archivia/move_executor.py#preview_conflict_move [src/archivia/move_executor.py:L37-L80]
- tests/test_large_moves.py#LargeFileMoveTests.test_large_video_conflict_hash_and_alternative [tests/test_large_moves.py:L81-L95] --calls (inferred)--> src/archivia/move_executor.py#preview_conflict_move [src/archivia/move_executor.py:L37-L80]
- tests/test_large_moves.py#LargeFileMoveTests.test_large_video_moves_with_integrity [tests/test_large_moves.py:L39-L55] --calls (inferred)--> src/archivia/move_executor.py#move_one_approved [src/archivia/move_executor.py:L83-L282]
- tests/test_move_executor.py#ApprovedMoveTests.move [tests/test_move_executor.py:L37-L43] --calls (inferred)--> src/archivia/move_executor.py#move_one_approved [src/archivia/move_executor.py:L83-L282]
- tests/test_nested_destination.py#NestedDestinationTests.test_never_moves_items_already_within_destination [tests/test_nested_destination.py:L51-L70] --calls (inferred)--> src/archivia/move_executor.py#move_one_approved [src/archivia/move_executor.py:L83-L282]
- tests/test_root_only_scope.py#RootOnlyScopeTests.test_executor_enforces_declared_root_only_scope [tests/test_root_only_scope.py:L86-L96] --calls (inferred)--> src/archivia/move_executor.py#move_one_approved [src/archivia/move_executor.py:L83-L282]
