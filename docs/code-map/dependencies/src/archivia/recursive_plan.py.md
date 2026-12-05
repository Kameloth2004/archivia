# src/archivia/recursive_plan.py

## Símbolos

- src/archivia/recursive_plan.py [src/archivia/recursive_plan.py:L1-L174]
- src/archivia/recursive_plan.py#propose_recursive_consolidation [src/archivia/recursive_plan.py:L22-L173]

## Relações de saída

- src/archivia/recursive_plan.py [src/archivia/recursive_plan.py:L1-L174] --contains (extracted)--> src/archivia/recursive_plan.py#propose_recursive_consolidation [src/archivia/recursive_plan.py:L22-L173]
- src/archivia/recursive_plan.py [src/archivia/recursive_plan.py:L1-L174] --imports (extracted)--> .catalog [referência não resolvida]
- src/archivia/recursive_plan.py [src/archivia/recursive_plan.py:L1-L174] --imports (extracted)--> .planner [referência não resolvida]
- src/archivia/recursive_plan.py [src/archivia/recursive_plan.py:L1-L174] --imports (extracted)--> datetime [referência não resolvida]
- src/archivia/recursive_plan.py [src/archivia/recursive_plan.py:L1-L174] --imports (extracted)--> os [referência não resolvida]
- src/archivia/recursive_plan.py [src/archivia/recursive_plan.py:L1-L174] --imports (extracted)--> pathlib [referência não resolvida]
- src/archivia/recursive_plan.py [src/archivia/recursive_plan.py:L1-L174] --imports (extracted)--> typing [referência não resolvida]
- src/archivia/recursive_plan.py#propose_recursive_consolidation [src/archivia/recursive_plan.py:L22-L173] --calls (inferred)--> src/archivia/catalog.py#query_catalog_page [src/archivia/catalog.py:L212-L347]
- src/archivia/recursive_plan.py#propose_recursive_consolidation [src/archivia/recursive_plan.py:L22-L173] --calls (inferred)--> src/archivia/planner.py#_contains_symlink [src/archivia/planner.py:L19-L21]

## Relações de entrada

- src/archivia/agent.py#FolderCatalogSession.prepare_recursive_plan [src/archivia/agent.py:L610-L625] --calls (inferred)--> src/archivia/recursive_plan.py#propose_recursive_consolidation [src/archivia/recursive_plan.py:L22-L173]
- src/archivia/agent.py#dispatch_tool [src/archivia/agent.py:L293-L463] --calls (inferred)--> src/archivia/recursive_plan.py#propose_recursive_consolidation [src/archivia/recursive_plan.py:L22-L173]
- src/archivia/recursive_plan.py [src/archivia/recursive_plan.py:L1-L174] --contains (extracted)--> src/archivia/recursive_plan.py#propose_recursive_consolidation [src/archivia/recursive_plan.py:L22-L173]
- tests/test_recursive_plan.py#RecursivePlanningTests.test_existing_destination_blocks_without_replacement [tests/test_recursive_plan.py:L60-L66] --calls (inferred)--> src/archivia/recursive_plan.py#propose_recursive_consolidation [src/archivia/recursive_plan.py:L22-L173]
- tests/test_recursive_plan.py#RecursivePlanningTests.test_nested_destination_skips_files_already_inside [tests/test_recursive_plan.py:L68-L81] --calls (inferred)--> src/archivia/recursive_plan.py#propose_recursive_consolidation [src/archivia/recursive_plan.py:L22-L173]
- tests/test_recursive_plan.py#RecursivePlanningTests.test_partial_plan_is_explicit [tests/test_recursive_plan.py:L50-L58] --calls (inferred)--> src/archivia/recursive_plan.py#propose_recursive_consolidation [src/archivia/recursive_plan.py:L22-L173]
- tests/test_recursive_plan.py#RecursivePlanningTests.test_recursion_and_name_conflicts_do_not_move_anything [tests/test_recursive_plan.py:L27-L48] --calls (inferred)--> src/archivia/recursive_plan.py#propose_recursive_consolidation [src/archivia/recursive_plan.py:L22-L173]
- tests/test_recursive_plan.py#RecursivePlanningTests.test_same_folder_is_still_rejected [tests/test_recursive_plan.py:L83-L87] --calls (inferred)--> src/archivia/recursive_plan.py#propose_recursive_consolidation [src/archivia/recursive_plan.py:L22-L173]
