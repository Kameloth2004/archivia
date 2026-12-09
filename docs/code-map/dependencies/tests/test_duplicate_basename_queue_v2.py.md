# tests/test_duplicate_basename_queue_v2.py

## Símbolos

- tests/test_duplicate_basename_queue_v2.py [tests/test_duplicate_basename_queue_v2.py:L1-L99]
- tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests [tests/test_duplicate_basename_queue_v2.py:L11-L94]
- tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests.setUp [tests/test_duplicate_basename_queue_v2.py:L12-L26]
- tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests.tearDown [tests/test_duplicate_basename_queue_v2.py:L28-L30]
- tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests.test_batch_also_continues_after_safe_ambiguity [tests/test_duplicate_basename_queue_v2.py:L79-L94]
- tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests.test_legacy_plan_ambiguous_item_is_safe_block_not_fatal_error [tests/test_duplicate_basename_queue_v2.py:L56-L77]
- tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests.test_plan_blocks_all_ambiguous_sources_and_moves_remaining [tests/test_duplicate_basename_queue_v2.py:L32-L54]

## Relações de saída

- tests/test_duplicate_basename_queue_v2.py [tests/test_duplicate_basename_queue_v2.py:L1-L99] --contains (extracted)--> tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests [tests/test_duplicate_basename_queue_v2.py:L11-L94]
- tests/test_duplicate_basename_queue_v2.py [tests/test_duplicate_basename_queue_v2.py:L1-L99] --imports (extracted)--> archivia.agent [referência não resolvida]
- tests/test_duplicate_basename_queue_v2.py [tests/test_duplicate_basename_queue_v2.py:L1-L99] --imports (extracted)--> archivia.batch_move [referência não resolvida]
- tests/test_duplicate_basename_queue_v2.py [tests/test_duplicate_basename_queue_v2.py:L1-L99] --imports (extracted)--> archivia.move_executor [referência não resolvida]
- tests/test_duplicate_basename_queue_v2.py [tests/test_duplicate_basename_queue_v2.py:L1-L99] --imports (extracted)--> archivia.queue_move [referência não resolvida]
- tests/test_duplicate_basename_queue_v2.py [tests/test_duplicate_basename_queue_v2.py:L1-L99] --imports (extracted)--> support [referência não resolvida]
- tests/test_duplicate_basename_queue_v2.py [tests/test_duplicate_basename_queue_v2.py:L1-L99] --imports (extracted)--> unittest [referência não resolvida]
- tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests [tests/test_duplicate_basename_queue_v2.py:L11-L94] --contains (extracted)--> tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests.setUp [tests/test_duplicate_basename_queue_v2.py:L12-L26]
- tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests [tests/test_duplicate_basename_queue_v2.py:L11-L94] --contains (extracted)--> tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests.tearDown [tests/test_duplicate_basename_queue_v2.py:L28-L30]
- tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests [tests/test_duplicate_basename_queue_v2.py:L11-L94] --contains (extracted)--> tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests.test_batch_also_continues_after_safe_ambiguity [tests/test_duplicate_basename_queue_v2.py:L79-L94]
- tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests [tests/test_duplicate_basename_queue_v2.py:L11-L94] --contains (extracted)--> tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests.test_legacy_plan_ambiguous_item_is_safe_block_not_fatal_error [tests/test_duplicate_basename_queue_v2.py:L56-L77]
- tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests [tests/test_duplicate_basename_queue_v2.py:L11-L94] --contains (extracted)--> tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests.test_plan_blocks_all_ambiguous_sources_and_moves_remaining [tests/test_duplicate_basename_queue_v2.py:L32-L54]
- tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests.setUp [tests/test_duplicate_basename_queue_v2.py:L12-L26] --calls (inferred)--> src/archivia/agent.py#FolderCatalogSession [src/archivia/agent.py:L555-L656]
- tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests.setUp [tests/test_duplicate_basename_queue_v2.py:L12-L26] --calls (inferred)--> tests/support.py#temporary_test_directory [tests/support.py:L17-L21]
- tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests.tearDown [tests/test_duplicate_basename_queue_v2.py:L28-L30] --calls (inferred)--> src/archivia/agent.py#FolderCatalogSession.close [src/archivia/agent.py:L648-L656]
- tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests.test_batch_also_continues_after_safe_ambiguity [tests/test_duplicate_basename_queue_v2.py:L79-L94] --calls (inferred)--> src/archivia/agent.py#FolderCatalogSession.prepare_recursive_plan [src/archivia/agent.py:L610-L625]
- tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests.test_batch_also_continues_after_safe_ambiguity [tests/test_duplicate_basename_queue_v2.py:L79-L94] --calls (inferred)--> src/archivia/batch_move.py#move_batch_approved [src/archivia/batch_move.py:L17-L84]
- tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests.test_legacy_plan_ambiguous_item_is_safe_block_not_fatal_error [tests/test_duplicate_basename_queue_v2.py:L56-L77] --calls (inferred)--> src/archivia/agent.py#FolderCatalogSession.prepare_recursive_plan [src/archivia/agent.py:L610-L625]
- tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests.test_legacy_plan_ambiguous_item_is_safe_block_not_fatal_error [tests/test_duplicate_basename_queue_v2.py:L56-L77] --calls (inferred)--> src/archivia/queue_move.py#move_queue_approved [src/archivia/queue_move.py:L17-L94]
- tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests.test_plan_blocks_all_ambiguous_sources_and_moves_remaining [tests/test_duplicate_basename_queue_v2.py:L32-L54] --calls (inferred)--> src/archivia/agent.py#FolderCatalogSession.prepare_recursive_plan [src/archivia/agent.py:L610-L625]
- tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests.test_plan_blocks_all_ambiguous_sources_and_moves_remaining [tests/test_duplicate_basename_queue_v2.py:L32-L54] --calls (inferred)--> src/archivia/queue_move.py#move_queue_approved [src/archivia/queue_move.py:L17-L94]

## Relações de entrada

- tests/test_duplicate_basename_queue_v2.py [tests/test_duplicate_basename_queue_v2.py:L1-L99] --contains (extracted)--> tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests [tests/test_duplicate_basename_queue_v2.py:L11-L94]
- tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests [tests/test_duplicate_basename_queue_v2.py:L11-L94] --contains (extracted)--> tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests.setUp [tests/test_duplicate_basename_queue_v2.py:L12-L26]
- tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests [tests/test_duplicate_basename_queue_v2.py:L11-L94] --contains (extracted)--> tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests.tearDown [tests/test_duplicate_basename_queue_v2.py:L28-L30]
- tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests [tests/test_duplicate_basename_queue_v2.py:L11-L94] --contains (extracted)--> tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests.test_batch_also_continues_after_safe_ambiguity [tests/test_duplicate_basename_queue_v2.py:L79-L94]
- tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests [tests/test_duplicate_basename_queue_v2.py:L11-L94] --contains (extracted)--> tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests.test_legacy_plan_ambiguous_item_is_safe_block_not_fatal_error [tests/test_duplicate_basename_queue_v2.py:L56-L77]
- tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests [tests/test_duplicate_basename_queue_v2.py:L11-L94] --contains (extracted)--> tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests.test_plan_blocks_all_ambiguous_sources_and_moves_remaining [tests/test_duplicate_basename_queue_v2.py:L32-L54]
