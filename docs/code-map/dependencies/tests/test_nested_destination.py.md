# tests/test_nested_destination.py

## Símbolos

- tests/test_nested_destination.py [tests/test_nested_destination.py:L1-L86]
- tests/test_nested_destination.py#NestedDestinationTests [tests/test_nested_destination.py:L10-L81]
- tests/test_nested_destination.py#NestedDestinationTests.setUp [tests/test_nested_destination.py:L11-L23]
- tests/test_nested_destination.py#NestedDestinationTests.tearDown [tests/test_nested_destination.py:L25-L27]
- tests/test_nested_destination.py#NestedDestinationTests.test_existing_name_collision_is_not_overwritten [tests/test_nested_destination.py:L72-L77]
- tests/test_nested_destination.py#NestedDestinationTests.test_identical_root_destination_is_rejected [tests/test_nested_destination.py:L79-L81]
- tests/test_nested_destination.py#NestedDestinationTests.test_moves_from_root_into_internal_directory [tests/test_nested_destination.py:L29-L49]
- tests/test_nested_destination.py#NestedDestinationTests.test_never_moves_items_already_within_destination [tests/test_nested_destination.py:L51-L70]

## Relações de saída

- tests/test_nested_destination.py [tests/test_nested_destination.py:L1-L86] --contains (extracted)--> tests/test_nested_destination.py#NestedDestinationTests [tests/test_nested_destination.py:L10-L81]
- tests/test_nested_destination.py [tests/test_nested_destination.py:L1-L86] --imports (extracted)--> archivia.agent [referência não resolvida]
- tests/test_nested_destination.py [tests/test_nested_destination.py:L1-L86] --imports (extracted)--> archivia.move_executor [referência não resolvida]
- tests/test_nested_destination.py [tests/test_nested_destination.py:L1-L86] --imports (extracted)--> archivia.queue_move [referência não resolvida]
- tests/test_nested_destination.py [tests/test_nested_destination.py:L1-L86] --imports (extracted)--> support [referência não resolvida]
- tests/test_nested_destination.py [tests/test_nested_destination.py:L1-L86] --imports (extracted)--> unittest [referência não resolvida]
- tests/test_nested_destination.py#NestedDestinationTests [tests/test_nested_destination.py:L10-L81] --contains (extracted)--> tests/test_nested_destination.py#NestedDestinationTests.setUp [tests/test_nested_destination.py:L11-L23]
- tests/test_nested_destination.py#NestedDestinationTests [tests/test_nested_destination.py:L10-L81] --contains (extracted)--> tests/test_nested_destination.py#NestedDestinationTests.tearDown [tests/test_nested_destination.py:L25-L27]
- tests/test_nested_destination.py#NestedDestinationTests [tests/test_nested_destination.py:L10-L81] --contains (extracted)--> tests/test_nested_destination.py#NestedDestinationTests.test_existing_name_collision_is_not_overwritten [tests/test_nested_destination.py:L72-L77]
- tests/test_nested_destination.py#NestedDestinationTests [tests/test_nested_destination.py:L10-L81] --contains (extracted)--> tests/test_nested_destination.py#NestedDestinationTests.test_identical_root_destination_is_rejected [tests/test_nested_destination.py:L79-L81]
- tests/test_nested_destination.py#NestedDestinationTests [tests/test_nested_destination.py:L10-L81] --contains (extracted)--> tests/test_nested_destination.py#NestedDestinationTests.test_moves_from_root_into_internal_directory [tests/test_nested_destination.py:L29-L49]
- tests/test_nested_destination.py#NestedDestinationTests [tests/test_nested_destination.py:L10-L81] --contains (extracted)--> tests/test_nested_destination.py#NestedDestinationTests.test_never_moves_items_already_within_destination [tests/test_nested_destination.py:L51-L70]
- tests/test_nested_destination.py#NestedDestinationTests.setUp [tests/test_nested_destination.py:L11-L23] --calls (inferred)--> src/archivia/agent.py#FolderCatalogSession [src/archivia/agent.py:L555-L656]
- tests/test_nested_destination.py#NestedDestinationTests.setUp [tests/test_nested_destination.py:L11-L23] --calls (inferred)--> src/archivia/agent.py#FolderCatalogSession.refresh [src/archivia/agent.py:L576-L598]
- tests/test_nested_destination.py#NestedDestinationTests.setUp [tests/test_nested_destination.py:L11-L23] --calls (inferred)--> tests/support.py#temporary_test_directory [tests/support.py:L17-L21]
- tests/test_nested_destination.py#NestedDestinationTests.tearDown [tests/test_nested_destination.py:L25-L27] --calls (inferred)--> src/archivia/agent.py#FolderCatalogSession.close [src/archivia/agent.py:L648-L656]
- tests/test_nested_destination.py#NestedDestinationTests.test_existing_name_collision_is_not_overwritten [tests/test_nested_destination.py:L72-L77] --calls (inferred)--> src/archivia/agent.py#FolderCatalogSession.prepare_recursive_plan [src/archivia/agent.py:L610-L625]
- tests/test_nested_destination.py#NestedDestinationTests.test_identical_root_destination_is_rejected [tests/test_nested_destination.py:L79-L81] --calls (inferred)--> src/archivia/agent.py#FolderCatalogSession.prepare_recursive_plan [src/archivia/agent.py:L610-L625]
- tests/test_nested_destination.py#NestedDestinationTests.test_moves_from_root_into_internal_directory [tests/test_nested_destination.py:L29-L49] --calls (inferred)--> src/archivia/agent.py#FolderCatalogSession.prepare_recursive_plan [src/archivia/agent.py:L610-L625]
- tests/test_nested_destination.py#NestedDestinationTests.test_moves_from_root_into_internal_directory [tests/test_nested_destination.py:L29-L49] --calls (inferred)--> src/archivia/queue_move.py#move_queue_approved [src/archivia/queue_move.py:L17-L94]
- tests/test_nested_destination.py#NestedDestinationTests.test_never_moves_items_already_within_destination [tests/test_nested_destination.py:L51-L70] --calls (inferred)--> src/archivia/agent.py#FolderCatalogSession.prepare_recursive_plan [src/archivia/agent.py:L610-L625]
- tests/test_nested_destination.py#NestedDestinationTests.test_never_moves_items_already_within_destination [tests/test_nested_destination.py:L51-L70] --calls (inferred)--> src/archivia/move_executor.py#move_one_approved [src/archivia/move_executor.py:L83-L282]

## Relações de entrada

- tests/test_nested_destination.py [tests/test_nested_destination.py:L1-L86] --contains (extracted)--> tests/test_nested_destination.py#NestedDestinationTests [tests/test_nested_destination.py:L10-L81]
- tests/test_nested_destination.py#NestedDestinationTests [tests/test_nested_destination.py:L10-L81] --contains (extracted)--> tests/test_nested_destination.py#NestedDestinationTests.setUp [tests/test_nested_destination.py:L11-L23]
- tests/test_nested_destination.py#NestedDestinationTests [tests/test_nested_destination.py:L10-L81] --contains (extracted)--> tests/test_nested_destination.py#NestedDestinationTests.tearDown [tests/test_nested_destination.py:L25-L27]
- tests/test_nested_destination.py#NestedDestinationTests [tests/test_nested_destination.py:L10-L81] --contains (extracted)--> tests/test_nested_destination.py#NestedDestinationTests.test_existing_name_collision_is_not_overwritten [tests/test_nested_destination.py:L72-L77]
- tests/test_nested_destination.py#NestedDestinationTests [tests/test_nested_destination.py:L10-L81] --contains (extracted)--> tests/test_nested_destination.py#NestedDestinationTests.test_identical_root_destination_is_rejected [tests/test_nested_destination.py:L79-L81]
- tests/test_nested_destination.py#NestedDestinationTests [tests/test_nested_destination.py:L10-L81] --contains (extracted)--> tests/test_nested_destination.py#NestedDestinationTests.test_moves_from_root_into_internal_directory [tests/test_nested_destination.py:L29-L49]
- tests/test_nested_destination.py#NestedDestinationTests [tests/test_nested_destination.py:L10-L81] --contains (extracted)--> tests/test_nested_destination.py#NestedDestinationTests.test_never_moves_items_already_within_destination [tests/test_nested_destination.py:L51-L70]
