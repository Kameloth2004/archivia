# tests/test_file_identity.py

## Símbolos

- tests/test_file_identity.py [tests/test_file_identity.py:L1-L63]
- tests/test_file_identity.py#FileIdentityAndRecursionTests [tests/test_file_identity.py:L14-L58]
- tests/test_file_identity.py#FileIdentityAndRecursionTests.test_identity_matches_previous_contract [tests/test_file_identity.py:L15-L24]
- tests/test_file_identity.py#FileIdentityAndRecursionTests.test_recursive_inventory_includes_nested_files_with_relative_path [tests/test_file_identity.py:L26-L42]
- tests/test_file_identity.py#FileIdentityAndRecursionTests.test_symlink_directory_not_followed [tests/test_file_identity.py:L45-L58]

## Relações de saída

- tests/test_file_identity.py [tests/test_file_identity.py:L1-L63] --contains (extracted)--> tests/test_file_identity.py#FileIdentityAndRecursionTests [tests/test_file_identity.py:L14-L58]
- tests/test_file_identity.py [tests/test_file_identity.py:L1-L63] --imports (extracted)--> archivia.file_identity [referência não resolvida]
- tests/test_file_identity.py [tests/test_file_identity.py:L1-L63] --imports (extracted)--> archivia.inventory [referência não resolvida]
- tests/test_file_identity.py [tests/test_file_identity.py:L1-L63] --imports (extracted)--> os [referência não resolvida]
- tests/test_file_identity.py [tests/test_file_identity.py:L1-L63] --imports (extracted)--> pathlib [referência não resolvida]
- tests/test_file_identity.py [tests/test_file_identity.py:L1-L63] --imports (extracted)--> tempfile [referência não resolvida]
- tests/test_file_identity.py [tests/test_file_identity.py:L1-L63] --imports (extracted)--> unittest [referência não resolvida]
- tests/test_file_identity.py#FileIdentityAndRecursionTests [tests/test_file_identity.py:L14-L58] --contains (extracted)--> tests/test_file_identity.py#FileIdentityAndRecursionTests.test_identity_matches_previous_contract [tests/test_file_identity.py:L15-L24]
- tests/test_file_identity.py#FileIdentityAndRecursionTests [tests/test_file_identity.py:L14-L58] --contains (extracted)--> tests/test_file_identity.py#FileIdentityAndRecursionTests.test_recursive_inventory_includes_nested_files_with_relative_path [tests/test_file_identity.py:L26-L42]
- tests/test_file_identity.py#FileIdentityAndRecursionTests [tests/test_file_identity.py:L14-L58] --contains (extracted)--> tests/test_file_identity.py#FileIdentityAndRecursionTests.test_symlink_directory_not_followed [tests/test_file_identity.py:L45-L58]
- tests/test_file_identity.py#FileIdentityAndRecursionTests.test_identity_matches_previous_contract [tests/test_file_identity.py:L15-L24] --calls (inferred)--> src/archivia/file_identity.py#file_identity [src/archivia/file_identity.py:L11-L13]
- tests/test_file_identity.py#FileIdentityAndRecursionTests.test_recursive_inventory_includes_nested_files_with_relative_path [tests/test_file_identity.py:L26-L42] --calls (inferred)--> src/archivia/inventory.py#inventory [src/archivia/inventory.py:L42-L115]
- tests/test_file_identity.py#FileIdentityAndRecursionTests.test_symlink_directory_not_followed [tests/test_file_identity.py:L45-L58] --calls (inferred)--> src/archivia/inventory.py#inventory [src/archivia/inventory.py:L42-L115]

## Relações de entrada

- tests/test_file_identity.py [tests/test_file_identity.py:L1-L63] --contains (extracted)--> tests/test_file_identity.py#FileIdentityAndRecursionTests [tests/test_file_identity.py:L14-L58]
- tests/test_file_identity.py#FileIdentityAndRecursionTests [tests/test_file_identity.py:L14-L58] --contains (extracted)--> tests/test_file_identity.py#FileIdentityAndRecursionTests.test_identity_matches_previous_contract [tests/test_file_identity.py:L15-L24]
- tests/test_file_identity.py#FileIdentityAndRecursionTests [tests/test_file_identity.py:L14-L58] --contains (extracted)--> tests/test_file_identity.py#FileIdentityAndRecursionTests.test_recursive_inventory_includes_nested_files_with_relative_path [tests/test_file_identity.py:L26-L42]
- tests/test_file_identity.py#FileIdentityAndRecursionTests [tests/test_file_identity.py:L14-L58] --contains (extracted)--> tests/test_file_identity.py#FileIdentityAndRecursionTests.test_symlink_directory_not_followed [tests/test_file_identity.py:L45-L58]
