# src/archivia/batch_move.py

## Símbolos

- src/archivia/batch_move.py [src/archivia/batch_move.py:L1-L85]
- src/archivia/batch_move.py#move_batch_approved [src/archivia/batch_move.py:L17-L84]

## Relações de saída

- src/archivia/batch_move.py [src/archivia/batch_move.py:L1-L85] --contains (extracted)--> src/archivia/batch_move.py#move_batch_approved [src/archivia/batch_move.py:L17-L84]
- src/archivia/batch_move.py [src/archivia/batch_move.py:L1-L85] --imports (extracted)--> .catalog [referência não resolvida]
- src/archivia/batch_move.py [src/archivia/batch_move.py:L1-L85] --imports (extracted)--> .move_executor [referência não resolvida]
- src/archivia/batch_move.py [src/archivia/batch_move.py:L1-L85] --imports (extracted)--> pathlib [referência não resolvida]
- src/archivia/batch_move.py [src/archivia/batch_move.py:L1-L85] --imports (extracted)--> typing [referência não resolvida]
- src/archivia/batch_move.py#move_batch_approved [src/archivia/batch_move.py:L17-L84] --calls (inferred)--> src/archivia/move_executor.py#move_one_approved [src/archivia/move_executor.py:L83-L282]

## Relações de entrada

- src/archivia/batch_move.py [src/archivia/batch_move.py:L1-L85] --contains (extracted)--> src/archivia/batch_move.py#move_batch_approved [src/archivia/batch_move.py:L17-L84]
- src/archivia/gui_worker.py#QueryWorker.run [src/archivia/gui_worker.py:L81-L210] --calls (inferred)--> src/archivia/batch_move.py#move_batch_approved [src/archivia/batch_move.py:L17-L84]
- src/archivia/quick_organization.py#QuickOrganization.execute.operation [src/archivia/quick_organization.py:L202-L222] --calls (inferred)--> src/archivia/batch_move.py#move_batch_approved [src/archivia/batch_move.py:L17-L84]
- tests/test_batch_move.py#SupervisedBatchTests.run_batch [tests/test_batch_move.py:L37-L42] --calls (inferred)--> src/archivia/batch_move.py#move_batch_approved [src/archivia/batch_move.py:L17-L84]
- tests/test_duplicate_basename_queue_v2.py#AmbiguousBasenameQueueTests.test_batch_also_continues_after_safe_ambiguity [tests/test_duplicate_basename_queue_v2.py:L79-L94] --calls (inferred)--> src/archivia/batch_move.py#move_batch_approved [src/archivia/batch_move.py:L17-L84]
