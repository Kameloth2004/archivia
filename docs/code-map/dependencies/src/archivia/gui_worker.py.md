# src/archivia/gui_worker.py

## Símbolos

- src/archivia/gui_worker.py [src/archivia/gui_worker.py:L1-L213]
- src/archivia/gui_worker.py#QueryWorker [src/archivia/gui_worker.py:L24-L210]
- src/archivia/gui_worker.py#QueryWorker.__init__ [src/archivia/gui_worker.py:L31-L79]
- src/archivia/gui_worker.py#QueryWorker.run [src/archivia/gui_worker.py:L81-L210]

## Relações de saída

- src/archivia/gui_worker.py [src/archivia/gui_worker.py:L1-L213] --contains (extracted)--> src/archivia/gui_worker.py#QueryWorker [src/archivia/gui_worker.py:L24-L210]
- src/archivia/gui_worker.py [src/archivia/gui_worker.py:L1-L213] --imports (extracted)--> .agent [referência não resolvida]
- src/archivia/gui_worker.py [src/archivia/gui_worker.py:L1-L213] --imports (extracted)--> .batch_move [referência não resolvida]
- src/archivia/gui_worker.py [src/archivia/gui_worker.py:L1-L213] --imports (extracted)--> .catalog [referência não resolvida]
- src/archivia/gui_worker.py [src/archivia/gui_worker.py:L1-L213] --imports (extracted)--> .cataloging [referência não resolvida]
- src/archivia/gui_worker.py [src/archivia/gui_worker.py:L1-L213] --imports (extracted)--> .duplicates [referência não resolvida]
- src/archivia/gui_worker.py [src/archivia/gui_worker.py:L1-L213] --imports (extracted)--> .inventory [referência não resolvida]
- src/archivia/gui_worker.py [src/archivia/gui_worker.py:L1-L213] --imports (extracted)--> .manual_copy [referência não resolvida]
- src/archivia/gui_worker.py [src/archivia/gui_worker.py:L1-L213] --imports (extracted)--> .move_executor [referência não resolvida]
- src/archivia/gui_worker.py [src/archivia/gui_worker.py:L1-L213] --imports (extracted)--> .planner [referência não resolvida]
- src/archivia/gui_worker.py [src/archivia/gui_worker.py:L1-L213] --imports (extracted)--> .queue_move [referência não resolvida]
- src/archivia/gui_worker.py [src/archivia/gui_worker.py:L1-L213] --imports (extracted)--> PySide6.QtCore [referência não resolvida]
- src/archivia/gui_worker.py [src/archivia/gui_worker.py:L1-L213] --imports (extracted)--> pathlib [referência não resolvida]
- src/archivia/gui_worker.py#QueryWorker [src/archivia/gui_worker.py:L24-L210] --contains (extracted)--> src/archivia/gui_worker.py#QueryWorker.__init__ [src/archivia/gui_worker.py:L31-L79]
- src/archivia/gui_worker.py#QueryWorker [src/archivia/gui_worker.py:L24-L210] --contains (extracted)--> src/archivia/gui_worker.py#QueryWorker.run [src/archivia/gui_worker.py:L81-L210]
- src/archivia/gui_worker.py#QueryWorker [src/archivia/gui_worker.py:L24-L210] --extends (inferred)--> QThread [referência não resolvida]
- src/archivia/gui_worker.py#QueryWorker.run [src/archivia/gui_worker.py:L81-L210] --calls (inferred)--> src/archivia/agent.py#ask_agent [src/archivia/agent.py:L483-L551]
- src/archivia/gui_worker.py#QueryWorker.run [src/archivia/gui_worker.py:L81-L210] --calls (inferred)--> src/archivia/batch_move.py#move_batch_approved [src/archivia/batch_move.py:L17-L84]
- src/archivia/gui_worker.py#QueryWorker.run [src/archivia/gui_worker.py:L81-L210] --calls (inferred)--> src/archivia/catalog.py#catalog_origins_summary [src/archivia/catalog.py:L374-L427]
- src/archivia/gui_worker.py#QueryWorker.run [src/archivia/gui_worker.py:L81-L210] --calls (inferred)--> src/archivia/catalog.py#catalog_summary [src/archivia/catalog.py:L165-L209]
- src/archivia/gui_worker.py#QueryWorker.run [src/archivia/gui_worker.py:L81-L210] --calls (inferred)--> src/archivia/catalog.py#list_catalog_scans [src/archivia/catalog.py:L350-L371]
- src/archivia/gui_worker.py#QueryWorker.run [src/archivia/gui_worker.py:L81-L210] --calls (inferred)--> src/archivia/catalog.py#query_catalog_page [src/archivia/catalog.py:L212-L347]
- src/archivia/gui_worker.py#QueryWorker.run [src/archivia/gui_worker.py:L81-L210] --calls (inferred)--> src/archivia/cataloging.py#catalog_verified_preview [src/archivia/cataloging.py:L14-L38]
- src/archivia/gui_worker.py#QueryWorker.run [src/archivia/gui_worker.py:L81-L210] --calls (inferred)--> src/archivia/duplicates.py#verify_duplicate_hashes [src/archivia/duplicates.py:L79-L219]
- src/archivia/gui_worker.py#QueryWorker.run [src/archivia/gui_worker.py:L81-L210] --calls (inferred)--> src/archivia/duplicates.py#verify_snapshot_duplicate_candidates [src/archivia/duplicates.py:L226-L406]
- src/archivia/gui_worker.py#QueryWorker.run [src/archivia/gui_worker.py:L81-L210] --calls (inferred)--> src/archivia/inventory.py#inventory [src/archivia/inventory.py:L42-L115]
- src/archivia/gui_worker.py#QueryWorker.run [src/archivia/gui_worker.py:L81-L210] --calls (inferred)--> src/archivia/manual_copy.py#copy_manual_image_verified [src/archivia/manual_copy.py:L87-L177]
- src/archivia/gui_worker.py#QueryWorker.run [src/archivia/gui_worker.py:L81-L210] --calls (inferred)--> src/archivia/move_executor.py#move_one_approved [src/archivia/move_executor.py:L83-L282]
- src/archivia/gui_worker.py#QueryWorker.run [src/archivia/gui_worker.py:L81-L210] --calls (inferred)--> src/archivia/planner.py#propose_date_moves [src/archivia/planner.py:L240-L380]
- src/archivia/gui_worker.py#QueryWorker.run [src/archivia/gui_worker.py:L81-L210] --calls (inferred)--> src/archivia/queue_move.py#move_queue_approved [src/archivia/queue_move.py:L17-L94]

## Relações de entrada

- src/archivia/gui.py#ArchivIAWindow._start_worker [src/archivia/gui.py:L2071-L2112] --calls (inferred)--> src/archivia/gui_worker.py#QueryWorker [src/archivia/gui_worker.py:L24-L210]
- src/archivia/gui_worker.py [src/archivia/gui_worker.py:L1-L213] --contains (extracted)--> src/archivia/gui_worker.py#QueryWorker [src/archivia/gui_worker.py:L24-L210]
- src/archivia/gui_worker.py#QueryWorker [src/archivia/gui_worker.py:L24-L210] --contains (extracted)--> src/archivia/gui_worker.py#QueryWorker.__init__ [src/archivia/gui_worker.py:L31-L79]
- src/archivia/gui_worker.py#QueryWorker [src/archivia/gui_worker.py:L24-L210] --contains (extracted)--> src/archivia/gui_worker.py#QueryWorker.run [src/archivia/gui_worker.py:L81-L210]
