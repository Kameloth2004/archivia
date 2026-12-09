# src/archivia/conflict_hash.py

## Símbolos

- src/archivia/conflict_hash.py [src/archivia/conflict_hash.py:L1-L102]
- src/archivia/conflict_hash.py#verify_plan_conflict [src/archivia/conflict_hash.py:L14-L101]
- src/archivia/conflict_hash.py#verify_plan_conflict.inconclusive [src/archivia/conflict_hash.py:L51-L53]

## Relações de saída

- src/archivia/conflict_hash.py [src/archivia/conflict_hash.py:L1-L102] --contains (extracted)--> src/archivia/conflict_hash.py#verify_plan_conflict [src/archivia/conflict_hash.py:L14-L101]
- src/archivia/conflict_hash.py [src/archivia/conflict_hash.py:L1-L102] --imports (extracted)--> .catalog [referência não resolvida]
- src/archivia/conflict_hash.py [src/archivia/conflict_hash.py:L1-L102] --imports (extracted)--> .duplicates [referência não resolvida]
- src/archivia/conflict_hash.py [src/archivia/conflict_hash.py:L1-L102] --imports (extracted)--> contextlib [referência não resolvida]
- src/archivia/conflict_hash.py [src/archivia/conflict_hash.py:L1-L102] --imports (extracted)--> datetime [referência não resolvida]
- src/archivia/conflict_hash.py [src/archivia/conflict_hash.py:L1-L102] --imports (extracted)--> pathlib [referência não resolvida]
- src/archivia/conflict_hash.py [src/archivia/conflict_hash.py:L1-L102] --imports (extracted)--> sqlite3 [referência não resolvida]
- src/archivia/conflict_hash.py [src/archivia/conflict_hash.py:L1-L102] --imports (extracted)--> typing [referência não resolvida]
- src/archivia/conflict_hash.py#verify_plan_conflict [src/archivia/conflict_hash.py:L14-L101] --calls (extracted)--> src/archivia/conflict_hash.py#verify_plan_conflict.inconclusive [src/archivia/conflict_hash.py:L51-L53]
- src/archivia/conflict_hash.py#verify_plan_conflict [src/archivia/conflict_hash.py:L14-L101] --calls (inferred)--> src/archivia/duplicates.py#_candidate_path [src/archivia/duplicates.py:L30-L42]
- src/archivia/conflict_hash.py#verify_plan_conflict [src/archivia/conflict_hash.py:L14-L101] --calls (inferred)--> src/archivia/duplicates.py#_is_symlink_component [src/archivia/duplicates.py:L23-L27]
- src/archivia/conflict_hash.py#verify_plan_conflict [src/archivia/conflict_hash.py:L14-L101] --calls (inferred)--> src/archivia/duplicates.py#_sha256_checked [src/archivia/duplicates.py:L45-L76]
- src/archivia/conflict_hash.py#verify_plan_conflict [src/archivia/conflict_hash.py:L14-L101] --contains (extracted)--> src/archivia/conflict_hash.py#verify_plan_conflict.inconclusive [src/archivia/conflict_hash.py:L51-L53]

## Relações de entrada

- src/archivia/agent.py#dispatch_tool [src/archivia/agent.py:L293-L463] --calls (inferred)--> src/archivia/conflict_hash.py#verify_plan_conflict [src/archivia/conflict_hash.py:L14-L101]
- src/archivia/conflict_hash.py [src/archivia/conflict_hash.py:L1-L102] --contains (extracted)--> src/archivia/conflict_hash.py#verify_plan_conflict [src/archivia/conflict_hash.py:L14-L101]
- src/archivia/conflict_hash.py#verify_plan_conflict [src/archivia/conflict_hash.py:L14-L101] --calls (extracted)--> src/archivia/conflict_hash.py#verify_plan_conflict.inconclusive [src/archivia/conflict_hash.py:L51-L53]
- src/archivia/conflict_hash.py#verify_plan_conflict [src/archivia/conflict_hash.py:L14-L101] --contains (extracted)--> src/archivia/conflict_hash.py#verify_plan_conflict.inconclusive [src/archivia/conflict_hash.py:L51-L53]
- src/archivia/conflict_report.py#conflict_resolution_report [src/archivia/conflict_report.py:L25-L123] --calls (inferred)--> src/archivia/conflict_hash.py#verify_plan_conflict [src/archivia/conflict_hash.py:L14-L101]
- src/archivia/move_executor.py#preview_conflict_move [src/archivia/move_executor.py:L37-L80] --calls (inferred)--> src/archivia/conflict_hash.py#verify_plan_conflict [src/archivia/conflict_hash.py:L14-L101]
