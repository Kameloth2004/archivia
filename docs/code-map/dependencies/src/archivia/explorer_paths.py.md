# src/archivia/explorer_paths.py

## Símbolos

- src/archivia/explorer_paths.py [src/archivia/explorer_paths.py:L1-L55]
- src/archivia/explorer_paths.py#_junction [src/archivia/explorer_paths.py:L8-L19]
- src/archivia/explorer_paths.py#contains_link [src/archivia/explorer_paths.py:L22-L25]
- src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L28-L52]

## Relações de saída

- src/archivia/explorer_paths.py [src/archivia/explorer_paths.py:L1-L55] --contains (extracted)--> src/archivia/explorer_paths.py#_junction [src/archivia/explorer_paths.py:L8-L19]
- src/archivia/explorer_paths.py [src/archivia/explorer_paths.py:L1-L55] --contains (extracted)--> src/archivia/explorer_paths.py#contains_link [src/archivia/explorer_paths.py:L22-L25]
- src/archivia/explorer_paths.py [src/archivia/explorer_paths.py:L1-L55] --contains (extracted)--> src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L28-L52]
- src/archivia/explorer_paths.py [src/archivia/explorer_paths.py:L1-L55] --imports (extracted)--> os [referência não resolvida]
- src/archivia/explorer_paths.py [src/archivia/explorer_paths.py:L1-L55] --imports (extracted)--> pathlib [referência não resolvida]
- src/archivia/explorer_paths.py [src/archivia/explorer_paths.py:L1-L55] --imports (extracted)--> stat [referência não resolvida]
- src/archivia/explorer_paths.py#contains_link [src/archivia/explorer_paths.py:L22-L25] --calls (extracted)--> src/archivia/explorer_paths.py#_junction [src/archivia/explorer_paths.py:L8-L19]
- src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L28-L52] --calls (extracted)--> src/archivia/explorer_paths.py#_junction [src/archivia/explorer_paths.py:L8-L19]
- src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L28-L52] --calls (extracted)--> src/archivia/explorer_paths.py#contains_link [src/archivia/explorer_paths.py:L22-L25]

## Relações de entrada

- src/archivia/duplicates.py#_is_symlink_component [src/archivia/duplicates.py:L23-L25] --calls (inferred)--> src/archivia/explorer_paths.py#contains_link [src/archivia/explorer_paths.py:L22-L25]
- src/archivia/explorer_paths.py [src/archivia/explorer_paths.py:L1-L55] --contains (extracted)--> src/archivia/explorer_paths.py#_junction [src/archivia/explorer_paths.py:L8-L19]
- src/archivia/explorer_paths.py [src/archivia/explorer_paths.py:L1-L55] --contains (extracted)--> src/archivia/explorer_paths.py#contains_link [src/archivia/explorer_paths.py:L22-L25]
- src/archivia/explorer_paths.py [src/archivia/explorer_paths.py:L1-L55] --contains (extracted)--> src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L28-L52]
- src/archivia/explorer_paths.py#contains_link [src/archivia/explorer_paths.py:L22-L25] --calls (extracted)--> src/archivia/explorer_paths.py#_junction [src/archivia/explorer_paths.py:L8-L19]
- src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L28-L52] --calls (extracted)--> src/archivia/explorer_paths.py#_junction [src/archivia/explorer_paths.py:L8-L19]
- src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L28-L52] --calls (extracted)--> src/archivia/explorer_paths.py#contains_link [src/archivia/explorer_paths.py:L22-L25]
- src/archivia/gui_explorer.py#ExplorerPanel._open_directory [src/archivia/gui_explorer.py:L368-L394] --calls (inferred)--> src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L28-L52]
- src/archivia/gui_explorer.py#ExplorerPanel._open_preview_for_item [src/archivia/gui_explorer.py:L636-L660] --calls (inferred)--> src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L28-L52]
- src/archivia/gui_explorer.py#ExplorerPanel._preview_sequence [src/archivia/gui_explorer.py:L617-L628] --calls (inferred)--> src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L28-L52]
- src/archivia/gui_explorer.py#ExplorerPanel._verify_selected_metadata [src/archivia/gui_explorer.py:L677-L699] --calls (inferred)--> src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L28-L52]
- src/archivia/gui_explorer.py#ExplorerPanel.set_active_folder [src/archivia/gui_explorer.py:L331-L361] --calls (inferred)--> src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L28-L52]
- src/archivia/planner.py#_contains_symlink [src/archivia/planner.py:L19-L22] --calls (inferred)--> src/archivia/explorer_paths.py#contains_link [src/archivia/explorer_paths.py:L22-L25]
- src/archivia/quick_catalog.py#read_folder [src/archivia/quick_catalog.py:L44-L92] --calls (inferred)--> src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L28-L52]
- src/archivia/quick_library.py#QuickLibrary.examine.operation [src/archivia/quick_library.py:L185-L191] --calls (inferred)--> src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L28-L52]
- src/archivia/quick_library.py#QuickLibrary.save.operation [src/archivia/quick_library.py:L200-L206] --calls (inferred)--> src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L28-L52]
- src/archivia/quick_organization.py#QuickOrganization._validate_scope [src/archivia/quick_organization.py:L126-L134] --calls (inferred)--> src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L28-L52]
- src/archivia/quick_thumbnails.py#valid_item [src/archivia/quick_thumbnails.py:L24-L36] --calls (inferred)--> src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L28-L52]
- tests/test_gui_explorer_v2.py#ExplorerV2Tests.test_directory_guard_denies_outside_and_symlinks [tests/test_gui_explorer_v2.py:L57-L68] --calls (inferred)--> src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L28-L52]
- tests/test_inventory.py#InventoryTests.test_junction_is_excluded_by_shared_validators [tests/test_inventory.py:L80-L99] --calls (inferred)--> src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L28-L52]
