# src/archivia/gui_navigation.py

## Símbolos

- src/archivia/gui_navigation.py [src/archivia/gui_navigation.py:L1-L18]
- src/archivia/gui_navigation.py#find_saved_snapshot [src/archivia/gui_navigation.py:L7-L17]

## Relações de saída

- src/archivia/gui_navigation.py [src/archivia/gui_navigation.py:L1-L18] --contains (extracted)--> src/archivia/gui_navigation.py#find_saved_snapshot [src/archivia/gui_navigation.py:L7-L17]
- src/archivia/gui_navigation.py [src/archivia/gui_navigation.py:L1-L18] --imports (extracted)--> typing [referência não resolvida]

## Relações de entrada

- src/archivia/gui.py#ArchivIAWindow._render_result [src/archivia/gui.py:L2221-L2637] --calls (inferred)--> src/archivia/gui_navigation.py#find_saved_snapshot [src/archivia/gui_navigation.py:L7-L17]
- src/archivia/gui_navigation.py [src/archivia/gui_navigation.py:L1-L18] --contains (extracted)--> src/archivia/gui_navigation.py#find_saved_snapshot [src/archivia/gui_navigation.py:L7-L17]
- tests/test_gui_navigation.py#SavedSnapshotNavigationTests.test_empty_history_does_not_falsely_confirm [tests/test_gui_navigation.py:L23-L24] --calls (inferred)--> src/archivia/gui_navigation.py#find_saved_snapshot [src/archivia/gui_navigation.py:L7-L17]
- tests/test_gui_navigation.py#SavedSnapshotNavigationTests.test_finds_exact_snapshot_not_simply_newest [tests/test_gui_navigation.py:L8-L15] --calls (inferred)--> src/archivia/gui_navigation.py#find_saved_snapshot [src/archivia/gui_navigation.py:L7-L17]
- tests/test_gui_navigation.py#SavedSnapshotNavigationTests.test_ignores_unrelated_history_rows [tests/test_gui_navigation.py:L26-L27] --calls (inferred)--> src/archivia/gui_navigation.py#find_saved_snapshot [src/archivia/gui_navigation.py:L7-L17]
- tests/test_gui_navigation.py#SavedSnapshotNavigationTests.test_rejects_invalid_snapshot_ids [tests/test_gui_navigation.py:L17-L21] --calls (inferred)--> src/archivia/gui_navigation.py#find_saved_snapshot [src/archivia/gui_navigation.py:L7-L17]
