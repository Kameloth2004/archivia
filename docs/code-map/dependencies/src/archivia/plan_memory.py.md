# src/archivia/plan_memory.py

## Símbolos

- src/archivia/plan_memory.py [src/archivia/plan_memory.py:L1-L88]
- src/archivia/plan_memory.py#blocked_details [src/archivia/plan_memory.py:L44-L87]
- src/archivia/plan_memory.py#latest_recursive_plan [src/archivia/plan_memory.py:L23-L41]

## Relações de saída

- src/archivia/plan_memory.py [src/archivia/plan_memory.py:L1-L88] --contains (extracted)--> src/archivia/plan_memory.py#blocked_details [src/archivia/plan_memory.py:L44-L87]
- src/archivia/plan_memory.py [src/archivia/plan_memory.py:L1-L88] --contains (extracted)--> src/archivia/plan_memory.py#latest_recursive_plan [src/archivia/plan_memory.py:L23-L41]
- src/archivia/plan_memory.py [src/archivia/plan_memory.py:L1-L88] --imports (extracted)--> copy [referência não resolvida]
- src/archivia/plan_memory.py [src/archivia/plan_memory.py:L1-L88] --imports (extracted)--> typing [referência não resolvida]

## Relações de entrada

- src/archivia/agent.py#ask_agent [src/archivia/agent.py:L483-L551] --calls (inferred)--> src/archivia/plan_memory.py#blocked_details [src/archivia/plan_memory.py:L44-L87]
- src/archivia/agent.py#ask_agent [src/archivia/agent.py:L483-L551] --calls (inferred)--> src/archivia/plan_memory.py#latest_recursive_plan [src/archivia/plan_memory.py:L23-L41]
- src/archivia/agent.py#dispatch_tool [src/archivia/agent.py:L293-L463] --calls (inferred)--> src/archivia/plan_memory.py#blocked_details [src/archivia/plan_memory.py:L44-L87]
- src/archivia/plan_memory.py [src/archivia/plan_memory.py:L1-L88] --contains (extracted)--> src/archivia/plan_memory.py#blocked_details [src/archivia/plan_memory.py:L44-L87]
- src/archivia/plan_memory.py [src/archivia/plan_memory.py:L1-L88] --contains (extracted)--> src/archivia/plan_memory.py#latest_recursive_plan [src/archivia/plan_memory.py:L23-L41]
- tests/test_plan_memory.py#PlanMemoryTests.test_filter_by_file_name_and_invalid_requests [tests/test_plan_memory.py:L33-L42] --calls (inferred)--> src/archivia/plan_memory.py#blocked_details [src/archivia/plan_memory.py:L44-L87]
- tests/test_plan_memory.py#PlanMemoryTests.test_memory_explains_conflict_without_claiming_duplicate [tests/test_plan_memory.py:L24-L31] --calls (inferred)--> src/archivia/plan_memory.py#blocked_details [src/archivia/plan_memory.py:L44-L87]
- tests/test_plan_memory.py#PlanMemoryTests.test_only_accepted_plan_from_current_snapshot_is_saved [tests/test_plan_memory.py:L44-L52] --calls (inferred)--> src/archivia/plan_memory.py#latest_recursive_plan [src/archivia/plan_memory.py:L23-L41]
