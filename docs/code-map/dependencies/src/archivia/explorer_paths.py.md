# src/archivia/explorer_paths.py

## Símbolos

- src/archivia/explorer_paths.py [src/archivia/explorer_paths.py:L1-L38]
- src/archivia/explorer_paths.py#_junction [src/archivia/explorer_paths.py:L7-L8]
- src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L11-L35]

## Relações de saída

- src/archivia/explorer_paths.py [src/archivia/explorer_paths.py:L1-L38] --contains (extracted)--> src/archivia/explorer_paths.py#_junction [src/archivia/explorer_paths.py:L7-L8]
- src/archivia/explorer_paths.py [src/archivia/explorer_paths.py:L1-L38] --contains (extracted)--> src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L11-L35]
- src/archivia/explorer_paths.py [src/archivia/explorer_paths.py:L1-L38] --imports (extracted)--> os [referência não resolvida]
- src/archivia/explorer_paths.py [src/archivia/explorer_paths.py:L1-L38] --imports (extracted)--> pathlib [referência não resolvida]
- src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L11-L35] --calls (extracted)--> src/archivia/explorer_paths.py#_junction [src/archivia/explorer_paths.py:L7-L8]

## Relações de entrada

- src/archivia/explorer_paths.py [src/archivia/explorer_paths.py:L1-L38] --contains (extracted)--> src/archivia/explorer_paths.py#_junction [src/archivia/explorer_paths.py:L7-L8]
- src/archivia/explorer_paths.py [src/archivia/explorer_paths.py:L1-L38] --contains (extracted)--> src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L11-L35]
- src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L11-L35] --calls (extracted)--> src/archivia/explorer_paths.py#_junction [src/archivia/explorer_paths.py:L7-L8]
- src/archivia/gui_explorer.py#ExplorerPanel._open_directory [src/archivia/gui_explorer.py:L368-L394] --calls (inferred)--> src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L11-L35]
- src/archivia/gui_explorer.py#ExplorerPanel._open_preview_for_item [src/archivia/gui_explorer.py:L636-L660] --calls (inferred)--> src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L11-L35]
- src/archivia/gui_explorer.py#ExplorerPanel._preview_sequence [src/archivia/gui_explorer.py:L617-L628] --calls (inferred)--> src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L11-L35]
- src/archivia/gui_explorer.py#ExplorerPanel._verify_selected_metadata [src/archivia/gui_explorer.py:L677-L699] --calls (inferred)--> src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L11-L35]
- src/archivia/gui_explorer.py#ExplorerPanel.set_active_folder [src/archivia/gui_explorer.py:L331-L361] --calls (inferred)--> src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L11-L35]
- src/archivia/quick_catalog.py#read_folder [src/archivia/quick_catalog.py:L43-L91] --calls (inferred)--> src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L11-L35]
- src/archivia/quick_library.py#QuickLibrary.examine.operation [src/archivia/quick_library.py:L185-L191] --calls (inferred)--> src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L11-L35]
- src/archivia/quick_library.py#QuickLibrary.save.operation [src/archivia/quick_library.py:L200-L206] --calls (inferred)--> src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L11-L35]
- src/archivia/quick_organization.py#QuickOrganization._validate_scope [src/archivia/quick_organization.py:L126-L134] --calls (inferred)--> src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L11-L35]
- src/archivia/quick_thumbnails.py#valid_item [src/archivia/quick_thumbnails.py:L24-L36] --calls (inferred)--> src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L11-L35]
- tests/test_gui_explorer_v2.py#ExplorerV2Tests.test_directory_guard_denies_outside_and_symlinks [tests/test_gui_explorer_v2.py:L57-L68] --calls (inferred)--> src/archivia/explorer_paths.py#safe_directory [src/archivia/explorer_paths.py:L11-L35]
