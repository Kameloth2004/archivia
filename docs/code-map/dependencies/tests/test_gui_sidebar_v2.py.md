# tests/test_gui_sidebar_v2.py

## Símbolos

- tests/test_gui_sidebar_v2.py [tests/test_gui_sidebar_v2.py:L1-L105]
- tests/test_gui_sidebar_v2.py#SidebarInteractionTests [tests/test_gui_sidebar_v2.py:L48-L100]
- tests/test_gui_sidebar_v2.py#SidebarInteractionTests.setUp [tests/test_gui_sidebar_v2.py:L53-L54]
- tests/test_gui_sidebar_v2.py#SidebarInteractionTests.setUpClass [tests/test_gui_sidebar_v2.py:L50-L51]
- tests/test_gui_sidebar_v2.py#SidebarInteractionTests.tearDown [tests/test_gui_sidebar_v2.py:L56-L57]
- tests/test_gui_sidebar_v2.py#SidebarInteractionTests.test_existing_programmatic_navigation_updates_sidebar [tests/test_gui_sidebar_v2.py:L85-L91]
- tests/test_gui_sidebar_v2.py#SidebarInteractionTests.test_sidebar_never_initiates_moves_or_scans [tests/test_gui_sidebar_v2.py:L93-L100]
- tests/test_gui_sidebar_v2.py#SidebarInteractionTests.test_six_navigation_buttons_and_highlight_follow_each_tab [tests/test_gui_sidebar_v2.py:L59-L83]
- tests/test_gui_sidebar_v2.py#SidebarStructureTests [tests/test_gui_sidebar_v2.py:L14-L37]
- tests/test_gui_sidebar_v2.py#SidebarStructureTests.test_maximizes_on_start_not_exclusive_fullscreen [tests/test_gui_sidebar_v2.py:L15-L20]
- tests/test_gui_sidebar_v2.py#SidebarStructureTests.test_sidebar_uses_same_tab_widget_and_horizontal_splitter [tests/test_gui_sidebar_v2.py:L22-L37]

## Relações de saída

- tests/test_gui_sidebar_v2.py [tests/test_gui_sidebar_v2.py:L1-L105] --contains (extracted)--> tests/test_gui_sidebar_v2.py#SidebarInteractionTests [tests/test_gui_sidebar_v2.py:L48-L100]
- tests/test_gui_sidebar_v2.py [tests/test_gui_sidebar_v2.py:L1-L105] --contains (extracted)--> tests/test_gui_sidebar_v2.py#SidebarStructureTests [tests/test_gui_sidebar_v2.py:L14-L37]
- tests/test_gui_sidebar_v2.py [tests/test_gui_sidebar_v2.py:L1-L105] --imports (extracted)--> PySide6.QtWidgets [referência não resolvida]
- tests/test_gui_sidebar_v2.py [tests/test_gui_sidebar_v2.py:L1-L105] --imports (extracted)--> archivia.gui [referência não resolvida]
- tests/test_gui_sidebar_v2.py [tests/test_gui_sidebar_v2.py:L1-L105] --imports (extracted)--> ast [referência não resolvida]
- tests/test_gui_sidebar_v2.py [tests/test_gui_sidebar_v2.py:L1-L105] --imports (extracted)--> os [referência não resolvida]
- tests/test_gui_sidebar_v2.py [tests/test_gui_sidebar_v2.py:L1-L105] --imports (extracted)--> pathlib [referência não resolvida]
- tests/test_gui_sidebar_v2.py [tests/test_gui_sidebar_v2.py:L1-L105] --imports (extracted)--> unittest [referência não resolvida]
- tests/test_gui_sidebar_v2.py#SidebarInteractionTests [tests/test_gui_sidebar_v2.py:L48-L100] --contains (extracted)--> tests/test_gui_sidebar_v2.py#SidebarInteractionTests.setUp [tests/test_gui_sidebar_v2.py:L53-L54]
- tests/test_gui_sidebar_v2.py#SidebarInteractionTests [tests/test_gui_sidebar_v2.py:L48-L100] --contains (extracted)--> tests/test_gui_sidebar_v2.py#SidebarInteractionTests.setUpClass [tests/test_gui_sidebar_v2.py:L50-L51]
- tests/test_gui_sidebar_v2.py#SidebarInteractionTests [tests/test_gui_sidebar_v2.py:L48-L100] --contains (extracted)--> tests/test_gui_sidebar_v2.py#SidebarInteractionTests.tearDown [tests/test_gui_sidebar_v2.py:L56-L57]
- tests/test_gui_sidebar_v2.py#SidebarInteractionTests [tests/test_gui_sidebar_v2.py:L48-L100] --contains (extracted)--> tests/test_gui_sidebar_v2.py#SidebarInteractionTests.test_existing_programmatic_navigation_updates_sidebar [tests/test_gui_sidebar_v2.py:L85-L91]
- tests/test_gui_sidebar_v2.py#SidebarInteractionTests [tests/test_gui_sidebar_v2.py:L48-L100] --contains (extracted)--> tests/test_gui_sidebar_v2.py#SidebarInteractionTests.test_sidebar_never_initiates_moves_or_scans [tests/test_gui_sidebar_v2.py:L93-L100]
- tests/test_gui_sidebar_v2.py#SidebarInteractionTests [tests/test_gui_sidebar_v2.py:L48-L100] --contains (extracted)--> tests/test_gui_sidebar_v2.py#SidebarInteractionTests.test_six_navigation_buttons_and_highlight_follow_each_tab [tests/test_gui_sidebar_v2.py:L59-L83]
- tests/test_gui_sidebar_v2.py#SidebarInteractionTests.setUp [tests/test_gui_sidebar_v2.py:L53-L54] --calls (inferred)--> src/archivia/gui.py#ArchivIAWindow [src/archivia/gui.py:L53-L2685]
- tests/test_gui_sidebar_v2.py#SidebarStructureTests [tests/test_gui_sidebar_v2.py:L14-L37] --contains (extracted)--> tests/test_gui_sidebar_v2.py#SidebarStructureTests.test_maximizes_on_start_not_exclusive_fullscreen [tests/test_gui_sidebar_v2.py:L15-L20]
- tests/test_gui_sidebar_v2.py#SidebarStructureTests [tests/test_gui_sidebar_v2.py:L14-L37] --contains (extracted)--> tests/test_gui_sidebar_v2.py#SidebarStructureTests.test_sidebar_uses_same_tab_widget_and_horizontal_splitter [tests/test_gui_sidebar_v2.py:L22-L37]

## Relações de entrada

- tests/test_gui_sidebar_v2.py [tests/test_gui_sidebar_v2.py:L1-L105] --contains (extracted)--> tests/test_gui_sidebar_v2.py#SidebarInteractionTests [tests/test_gui_sidebar_v2.py:L48-L100]
- tests/test_gui_sidebar_v2.py [tests/test_gui_sidebar_v2.py:L1-L105] --contains (extracted)--> tests/test_gui_sidebar_v2.py#SidebarStructureTests [tests/test_gui_sidebar_v2.py:L14-L37]
- tests/test_gui_sidebar_v2.py#SidebarInteractionTests [tests/test_gui_sidebar_v2.py:L48-L100] --contains (extracted)--> tests/test_gui_sidebar_v2.py#SidebarInteractionTests.setUp [tests/test_gui_sidebar_v2.py:L53-L54]
- tests/test_gui_sidebar_v2.py#SidebarInteractionTests [tests/test_gui_sidebar_v2.py:L48-L100] --contains (extracted)--> tests/test_gui_sidebar_v2.py#SidebarInteractionTests.setUpClass [tests/test_gui_sidebar_v2.py:L50-L51]
- tests/test_gui_sidebar_v2.py#SidebarInteractionTests [tests/test_gui_sidebar_v2.py:L48-L100] --contains (extracted)--> tests/test_gui_sidebar_v2.py#SidebarInteractionTests.tearDown [tests/test_gui_sidebar_v2.py:L56-L57]
- tests/test_gui_sidebar_v2.py#SidebarInteractionTests [tests/test_gui_sidebar_v2.py:L48-L100] --contains (extracted)--> tests/test_gui_sidebar_v2.py#SidebarInteractionTests.test_existing_programmatic_navigation_updates_sidebar [tests/test_gui_sidebar_v2.py:L85-L91]
- tests/test_gui_sidebar_v2.py#SidebarInteractionTests [tests/test_gui_sidebar_v2.py:L48-L100] --contains (extracted)--> tests/test_gui_sidebar_v2.py#SidebarInteractionTests.test_sidebar_never_initiates_moves_or_scans [tests/test_gui_sidebar_v2.py:L93-L100]
- tests/test_gui_sidebar_v2.py#SidebarInteractionTests [tests/test_gui_sidebar_v2.py:L48-L100] --contains (extracted)--> tests/test_gui_sidebar_v2.py#SidebarInteractionTests.test_six_navigation_buttons_and_highlight_follow_each_tab [tests/test_gui_sidebar_v2.py:L59-L83]
- tests/test_gui_sidebar_v2.py#SidebarStructureTests [tests/test_gui_sidebar_v2.py:L14-L37] --contains (extracted)--> tests/test_gui_sidebar_v2.py#SidebarStructureTests.test_maximizes_on_start_not_exclusive_fullscreen [tests/test_gui_sidebar_v2.py:L15-L20]
- tests/test_gui_sidebar_v2.py#SidebarStructureTests [tests/test_gui_sidebar_v2.py:L14-L37] --contains (extracted)--> tests/test_gui_sidebar_v2.py#SidebarStructureTests.test_sidebar_uses_same_tab_widget_and_horizontal_splitter [tests/test_gui_sidebar_v2.py:L22-L37]
