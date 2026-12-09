# src/archivia/conflict_report.py

## Símbolos

- src/archivia/conflict_report.py [src/archivia/conflict_report.py:L1-L124]
- src/archivia/conflict_report.py#_suggest_unused_name [src/archivia/conflict_report.py:L14-L22]
- src/archivia/conflict_report.py#conflict_resolution_report [src/archivia/conflict_report.py:L25-L123]

## Relações de saída

- src/archivia/conflict_report.py [src/archivia/conflict_report.py:L1-L124] --contains (extracted)--> src/archivia/conflict_report.py#_suggest_unused_name [src/archivia/conflict_report.py:L14-L22]
- src/archivia/conflict_report.py [src/archivia/conflict_report.py:L1-L124] --contains (extracted)--> src/archivia/conflict_report.py#conflict_resolution_report [src/archivia/conflict_report.py:L25-L123]
- src/archivia/conflict_report.py [src/archivia/conflict_report.py:L1-L124] --imports (extracted)--> .catalog [referência não resolvida]
- src/archivia/conflict_report.py [src/archivia/conflict_report.py:L1-L124] --imports (extracted)--> .conflict_hash [referência não resolvida]
- src/archivia/conflict_report.py [src/archivia/conflict_report.py:L1-L124] --imports (extracted)--> pathlib [referência não resolvida]
- src/archivia/conflict_report.py [src/archivia/conflict_report.py:L1-L124] --imports (extracted)--> typing [referência não resolvida]
- src/archivia/conflict_report.py#conflict_resolution_report [src/archivia/conflict_report.py:L25-L123] --calls (extracted)--> src/archivia/conflict_report.py#_suggest_unused_name [src/archivia/conflict_report.py:L14-L22]
- src/archivia/conflict_report.py#conflict_resolution_report [src/archivia/conflict_report.py:L25-L123] --calls (inferred)--> src/archivia/conflict_hash.py#verify_plan_conflict [src/archivia/conflict_hash.py:L14-L101]

## Relações de entrada

- src/archivia/agent.py#dispatch_tool [src/archivia/agent.py:L293-L463] --calls (inferred)--> src/archivia/conflict_report.py#conflict_resolution_report [src/archivia/conflict_report.py:L25-L123]
- src/archivia/conflict_report.py [src/archivia/conflict_report.py:L1-L124] --contains (extracted)--> src/archivia/conflict_report.py#_suggest_unused_name [src/archivia/conflict_report.py:L14-L22]
- src/archivia/conflict_report.py [src/archivia/conflict_report.py:L1-L124] --contains (extracted)--> src/archivia/conflict_report.py#conflict_resolution_report [src/archivia/conflict_report.py:L25-L123]
- src/archivia/conflict_report.py#conflict_resolution_report [src/archivia/conflict_report.py:L25-L123] --calls (extracted)--> src/archivia/conflict_report.py#_suggest_unused_name [src/archivia/conflict_report.py:L14-L22]
- src/archivia/move_executor.py#preview_conflict_move [src/archivia/move_executor.py:L37-L80] --calls (inferred)--> src/archivia/conflict_report.py#_suggest_unused_name [src/archivia/conflict_report.py:L14-L22]
