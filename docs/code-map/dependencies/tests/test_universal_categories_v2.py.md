# tests/test_universal_categories_v2.py

## Símbolos

- tests/test_universal_categories_v2.py [tests/test_universal_categories_v2.py:L1-L146]
- tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests [tests/test_universal_categories_v2.py:L27-L141]
- tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests.test_agent_simulations_accept_universal_categories_without_writing [tests/test_universal_categories_v2.py:L95-L126]
- tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests.test_category_list_has_all_indexed_groups [tests/test_universal_categories_v2.py:L28-L33]
- tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests.test_conflicts_cannot_overwrite_documents_or_other_files [tests/test_universal_categories_v2.py:L128-L141]
- tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests.test_other_includes_files_without_extension [tests/test_universal_categories_v2.py:L84-L93]
- tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests.test_root_only_plans_and_moves_every_category_safely [tests/test_universal_categories_v2.py:L35-L82]

## Relações de saída

- tests/test_universal_categories_v2.py [tests/test_universal_categories_v2.py:L1-L146] --contains (extracted)--> tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests [tests/test_universal_categories_v2.py:L27-L141]
- tests/test_universal_categories_v2.py [tests/test_universal_categories_v2.py:L1-L146] --imports (extracted)--> archivia.agent [referência não resolvida]
- tests/test_universal_categories_v2.py [tests/test_universal_categories_v2.py:L1-L146] --imports (extracted)--> archivia.inventory [referência não resolvida]
- tests/test_universal_categories_v2.py [tests/test_universal_categories_v2.py:L1-L146] --imports (extracted)--> archivia.move_executor [referência não resolvida]
- tests/test_universal_categories_v2.py [tests/test_universal_categories_v2.py:L1-L146] --imports (extracted)--> archivia.planner [referência não resolvida]
- tests/test_universal_categories_v2.py [tests/test_universal_categories_v2.py:L1-L146] --imports (extracted)--> archivia.queue_move [referência não resolvida]
- tests/test_universal_categories_v2.py [tests/test_universal_categories_v2.py:L1-L146] --imports (extracted)--> contextlib [referência não resolvida]
- tests/test_universal_categories_v2.py [tests/test_universal_categories_v2.py:L1-L146] --imports (extracted)--> support [referência não resolvida]
- tests/test_universal_categories_v2.py [tests/test_universal_categories_v2.py:L1-L146] --imports (extracted)--> unittest [referência não resolvida]
- tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests [tests/test_universal_categories_v2.py:L27-L141] --contains (extracted)--> tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests.test_agent_simulations_accept_universal_categories_without_writing [tests/test_universal_categories_v2.py:L95-L126]
- tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests [tests/test_universal_categories_v2.py:L27-L141] --contains (extracted)--> tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests.test_category_list_has_all_indexed_groups [tests/test_universal_categories_v2.py:L28-L33]
- tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests [tests/test_universal_categories_v2.py:L27-L141] --contains (extracted)--> tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests.test_conflicts_cannot_overwrite_documents_or_other_files [tests/test_universal_categories_v2.py:L128-L141]
- tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests [tests/test_universal_categories_v2.py:L27-L141] --contains (extracted)--> tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests.test_other_includes_files_without_extension [tests/test_universal_categories_v2.py:L84-L93]
- tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests [tests/test_universal_categories_v2.py:L27-L141] --contains (extracted)--> tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests.test_root_only_plans_and_moves_every_category_safely [tests/test_universal_categories_v2.py:L35-L82]
- tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests.test_agent_simulations_accept_universal_categories_without_writing [tests/test_universal_categories_v2.py:L95-L126] --calls (inferred)--> src/archivia/agent.py#FolderCatalogSession [src/archivia/agent.py:L555-L656]
- tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests.test_agent_simulations_accept_universal_categories_without_writing [tests/test_universal_categories_v2.py:L95-L126] --calls (inferred)--> src/archivia/agent.py#dispatch_tool [src/archivia/agent.py:L293-L463]
- tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests.test_agent_simulations_accept_universal_categories_without_writing [tests/test_universal_categories_v2.py:L95-L126] --calls (inferred)--> tests/support.py#temporary_test_directory [tests/support.py:L17-L21]
- tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests.test_conflicts_cannot_overwrite_documents_or_other_files [tests/test_universal_categories_v2.py:L128-L141] --calls (inferred)--> src/archivia/agent.py#FolderCatalogSession [src/archivia/agent.py:L555-L656]
- tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests.test_conflicts_cannot_overwrite_documents_or_other_files [tests/test_universal_categories_v2.py:L128-L141] --calls (inferred)--> tests/support.py#temporary_test_directory [tests/support.py:L17-L21]
- tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests.test_other_includes_files_without_extension [tests/test_universal_categories_v2.py:L84-L93] --calls (inferred)--> src/archivia/inventory.py#inventory [src/archivia/inventory.py:L42-L115]
- tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests.test_other_includes_files_without_extension [tests/test_universal_categories_v2.py:L84-L93] --calls (inferred)--> tests/support.py#temporary_test_directory [tests/support.py:L17-L21]
- tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests.test_root_only_plans_and_moves_every_category_safely [tests/test_universal_categories_v2.py:L35-L82] --calls (inferred)--> src/archivia/agent.py#FolderCatalogSession [src/archivia/agent.py:L555-L656]
- tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests.test_root_only_plans_and_moves_every_category_safely [tests/test_universal_categories_v2.py:L35-L82] --calls (inferred)--> src/archivia/queue_move.py#move_queue_approved [src/archivia/queue_move.py:L17-L94]
- tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests.test_root_only_plans_and_moves_every_category_safely [tests/test_universal_categories_v2.py:L35-L82] --calls (inferred)--> tests/support.py#temporary_test_directory [tests/support.py:L17-L21]

## Relações de entrada

- tests/test_universal_categories_v2.py [tests/test_universal_categories_v2.py:L1-L146] --contains (extracted)--> tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests [tests/test_universal_categories_v2.py:L27-L141]
- tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests [tests/test_universal_categories_v2.py:L27-L141] --contains (extracted)--> tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests.test_agent_simulations_accept_universal_categories_without_writing [tests/test_universal_categories_v2.py:L95-L126]
- tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests [tests/test_universal_categories_v2.py:L27-L141] --contains (extracted)--> tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests.test_category_list_has_all_indexed_groups [tests/test_universal_categories_v2.py:L28-L33]
- tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests [tests/test_universal_categories_v2.py:L27-L141] --contains (extracted)--> tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests.test_conflicts_cannot_overwrite_documents_or_other_files [tests/test_universal_categories_v2.py:L128-L141]
- tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests [tests/test_universal_categories_v2.py:L27-L141] --contains (extracted)--> tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests.test_other_includes_files_without_extension [tests/test_universal_categories_v2.py:L84-L93]
- tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests [tests/test_universal_categories_v2.py:L27-L141] --contains (extracted)--> tests/test_universal_categories_v2.py#UniversalCategoriesV2Tests.test_root_only_plans_and_moves_every_category_safely [tests/test_universal_categories_v2.py:L35-L82]
