# tests/test_gui_navigation.py

## Símbolos

- tests/test_gui_navigation.py [tests/test_gui_navigation.py:L1-L28]
- tests/test_gui_navigation.py#SavedSnapshotNavigationTests [tests/test_gui_navigation.py:L7-L27]
- tests/test_gui_navigation.py#SavedSnapshotNavigationTests.test_empty_history_does_not_falsely_confirm [tests/test_gui_navigation.py:L23-L24]
- tests/test_gui_navigation.py#SavedSnapshotNavigationTests.test_finds_exact_snapshot_not_simply_newest [tests/test_gui_navigation.py:L8-L15]
- tests/test_gui_navigation.py#SavedSnapshotNavigationTests.test_ignores_unrelated_history_rows [tests/test_gui_navigation.py:L26-L27]
- tests/test_gui_navigation.py#SavedSnapshotNavigationTests.test_rejects_invalid_snapshot_ids [tests/test_gui_navigation.py:L17-L21]

## Relações de saída

- tests/test_gui_navigation.py [tests/test_gui_navigation.py:L1-L28] --contains (extracted)--> tests/test_gui_navigation.py#SavedSnapshotNavigationTests [tests/test_gui_navigation.py:L7-L27]
- tests/test_gui_navigation.py [tests/test_gui_navigation.py:L1-L28] --imports (extracted)--> archivia.gui_navigation [referência não resolvida]
- tests/test_gui_navigation.py [tests/test_gui_navigation.py:L1-L28] --imports (extracted)--> unittest [referência não resolvida]
- tests/test_gui_navigation.py#SavedSnapshotNavigationTests [tests/test_gui_navigation.py:L7-L27] --contains (extracted)--> tests/test_gui_navigation.py#SavedSnapshotNavigationTests.test_empty_history_does_not_falsely_confirm [tests/test_gui_navigation.py:L23-L24]
- tests/test_gui_navigation.py#SavedSnapshotNavigationTests [tests/test_gui_navigation.py:L7-L27] --contains (extracted)--> tests/test_gui_navigation.py#SavedSnapshotNavigationTests.test_finds_exact_snapshot_not_simply_newest [tests/test_gui_navigation.py:L8-L15]
- tests/test_gui_navigation.py#SavedSnapshotNavigationTests [tests/test_gui_navigation.py:L7-L27] --contains (extracted)--> tests/test_gui_navigation.py#SavedSnapshotNavigationTests.test_ignores_unrelated_history_rows [tests/test_gui_navigation.py:L26-L27]
- tests/test_gui_navigation.py#SavedSnapshotNavigationTests [tests/test_gui_navigation.py:L7-L27] --contains (extracted)--> tests/test_gui_navigation.py#SavedSnapshotNavigationTests.test_rejects_invalid_snapshot_ids [tests/test_gui_navigation.py:L17-L21]
- tests/test_gui_navigation.py#SavedSnapshotNavigationTests.test_empty_history_does_not_falsely_confirm [tests/test_gui_navigation.py:L23-L24] --calls (inferred)--> src/archivia/gui_navigation.py#find_saved_snapshot [src/archivia/gui_navigation.py:L7-L17]
- tests/test_gui_navigation.py#SavedSnapshotNavigationTests.test_finds_exact_snapshot_not_simply_newest [tests/test_gui_navigation.py:L8-L15] --calls (inferred)--> src/archivia/gui_navigation.py#find_saved_snapshot [src/archivia/gui_navigation.py:L7-L17]
- tests/test_gui_navigation.py#SavedSnapshotNavigationTests.test_ignores_unrelated_history_rows [tests/test_gui_navigation.py:L26-L27] --calls (inferred)--> src/archivia/gui_navigation.py#find_saved_snapshot [src/archivia/gui_navigation.py:L7-L17]
- tests/test_gui_navigation.py#SavedSnapshotNavigationTests.test_rejects_invalid_snapshot_ids [tests/test_gui_navigation.py:L17-L21] --calls (inferred)--> src/archivia/gui_navigation.py#find_saved_snapshot [src/archivia/gui_navigation.py:L7-L17]

## Relações de entrada

- tests/test_gui_navigation.py [tests/test_gui_navigation.py:L1-L28] --contains (extracted)--> tests/test_gui_navigation.py#SavedSnapshotNavigationTests [tests/test_gui_navigation.py:L7-L27]
- tests/test_gui_navigation.py#SavedSnapshotNavigationTests [tests/test_gui_navigation.py:L7-L27] --contains (extracted)--> tests/test_gui_navigation.py#SavedSnapshotNavigationTests.test_empty_history_does_not_falsely_confirm [tests/test_gui_navigation.py:L23-L24]
- tests/test_gui_navigation.py#SavedSnapshotNavigationTests [tests/test_gui_navigation.py:L7-L27] --contains (extracted)--> tests/test_gui_navigation.py#SavedSnapshotNavigationTests.test_finds_exact_snapshot_not_simply_newest [tests/test_gui_navigation.py:L8-L15]
- tests/test_gui_navigation.py#SavedSnapshotNavigationTests [tests/test_gui_navigation.py:L7-L27] --contains (extracted)--> tests/test_gui_navigation.py#SavedSnapshotNavigationTests.test_ignores_unrelated_history_rows [tests/test_gui_navigation.py:L26-L27]
- tests/test_gui_navigation.py#SavedSnapshotNavigationTests [tests/test_gui_navigation.py:L7-L27] --contains (extracted)--> tests/test_gui_navigation.py#SavedSnapshotNavigationTests.test_rejects_invalid_snapshot_ids [tests/test_gui_navigation.py:L17-L21]
