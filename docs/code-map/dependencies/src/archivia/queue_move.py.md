# src/archivia/queue_move.py

## Símbolos

- src/archivia/queue_move.py [src/archivia/queue_move.py:L1-L95]
- src/archivia/queue_move.py#move_queue_approved [src/archivia/queue_move.py:L17-L94]

## Relações de saída

- src/archivia/queue_move.py [src/archivia/queue_move.py:L1-L95] --contains (extracted)--> src/archivia/queue_move.py#move_queue_approved [src/archivia/queue_move.py:L17-L94]
- src/archivia/queue_move.py [src/archivia/queue_move.py:L1-L95] --imports (extracted)--> .catalog [referência não resolvida]
- src/archivia/queue_move.py [src/archivia/queue_move.py:L1-L95] --imports (extracted)--> .move_executor [referência não resolvida]
- src/archivia/queue_move.py [src/archivia/queue_move.py:L1-L95] --imports (extracted)--> pathlib [referência não resolvida]
- src/archivia/queue_move.py [src/archivia/queue_move.py:L1-L95] --imports (extracted)--> typing [referência não resolvida]
- src/archivia/queue_move.py#move_queue_approved [src/archivia/queue_move.py:L17-L94] --calls (inferred)--> src/archivia/move_executor.py#move_one_approved [src/archivia/move_executor.py:L83-L282]

## Relações de entrada

- src/archivia/gui_worker.py#QueryWorker.run [src/archivia/gui_worker.py:L81-L210] --calls (inferred)--> src/archivia/queue_move.py#move_queue_approved [src/archivia/queue_move.py:L17-L94]
- src/archivia/queue_move.py [src/archivia/queue_move.py:L1-L95] --contains (extracted)--> src/archivia/queue_move.py#move_queue_approved [src/archivia/queue_move.py:L17-L94]
- src/archivia/quick_organization.py#QuickOrganization.execute.operation [src/archivia/quick_organization.py:L202-L222] --calls (inferred)--> src/archivia/queue_move.py#move_queue_approved [src/archivia/queue_move.py:L17-L94]
- tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests.test_legacy_plan_ambiguous_item_is_safe_block_not_fatal_error [tests/test_duplicate_basename_queue_v2.py:L56-L77] --calls (inferred)--> src/archivia/queue_move.py#move_queue_approved [src/archivia/queue_move.py:L17-L94]
- tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests.test_plan_blocks_all_ambiguous_sources_and_moves_remaining [tests/test_duplicate_basename_queue_v2.py:L32-L54] --calls (inferred)--> src/archivia/queue_move.py#move_queue_approved [src/archivia/queue_move.py:L17-L94]
- tests/test_large_moves.py#LargeFileMoveTests.test_large_audio_queue_continues_through_safe_collision [tests/test_large_moves.py:L57-L79] --calls (inferred)--> src/archivia/queue_move.py#move_queue_approved [src/archivia/queue_move.py:L17-L94]
- tests/test_large_moves.py#LargeFileMoveTests.test_unsafe_failure_stops_queue [tests/test_large_moves.py:L97-L116] --calls (inferred)--> src/archivia/queue_move.py#move_queue_approved [src/archivia/queue_move.py:L17-L94]
- tests/test_nested_destination.py#NestedDestinationTests.test_moves_from_root_into_internal_directory [tests/test_nested_destination.py:L29-L49] --calls (inferred)--> src/archivia/queue_move.py#move_queue_approved [src/archivia/queue_move.py:L17-L94]
- tests/test_queue_move.py#QueueMoveTests.run_queue [tests/test_queue_move.py:L33-L38] --calls (inferred)--> src/archivia/queue_move.py#move_queue_approved [src/archivia/queue_move.py:L17-L94]
- tests/test_root_only_scope.py#RootOnlyScopeTests.test_real_move_only_root_and_preserves_subfolder_contents [tests/test_root_only_scope.py:L56-L75] --calls (inferred)--> src/archivia/queue_move.py#move_queue_approved [src/archivia/queue_move.py:L17-L94]
- tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests.test_root_only_plans_and_moves_every_category_safely [tests/test_universal_categories_v2.py:L35-L82] --calls (inferred)--> src/archivia/queue_move.py#move_queue_approved [src/archivia/queue_move.py:L17-L94]
