# src/archivia/copy_test.py

## Símbolos

- src/archivia/copy_test.py [src/archivia/copy_test.py:L1-L162]
- src/archivia/copy_test.py#_copy_locked [src/archivia/copy_test.py:L68-L161]
- src/archivia/copy_test.py#_hash_descriptor [src/archivia/copy_test.py:L25-L30]
- src/archivia/copy_test.py#copy_verified_fixture [src/archivia/copy_test.py:L33-L65]

## Relações de saída

- src/archivia/copy_test.py [src/archivia/copy_test.py:L1-L162] --contains (extracted)--> src/archivia/copy_test.py#_copy_locked [src/archivia/copy_test.py:L68-L161]
- src/archivia/copy_test.py [src/archivia/copy_test.py:L1-L162] --contains (extracted)--> src/archivia/copy_test.py#_hash_descriptor [src/archivia/copy_test.py:L25-L30]
- src/archivia/copy_test.py [src/archivia/copy_test.py:L1-L162] --contains (extracted)--> src/archivia/copy_test.py#copy_verified_fixture [src/archivia/copy_test.py:L33-L65]
- src/archivia/copy_test.py [src/archivia/copy_test.py:L1-L162] --imports (extracted)--> .catalog [referência não resolvida]
- src/archivia/copy_test.py [src/archivia/copy_test.py:L1-L162] --imports (extracted)--> .executor [referência não resolvida]
- src/archivia/copy_test.py [src/archivia/copy_test.py:L1-L162] --imports (extracted)--> .planner [referência não resolvida]
- src/archivia/copy_test.py [src/archivia/copy_test.py:L1-L162] --imports (extracted)--> hashlib [referência não resolvida]
- src/archivia/copy_test.py [src/archivia/copy_test.py:L1-L162] --imports (extracted)--> os [referência não resolvida]
- src/archivia/copy_test.py [src/archivia/copy_test.py:L1-L162] --imports (extracted)--> pathlib [referência não resolvida]
- src/archivia/copy_test.py [src/archivia/copy_test.py:L1-L162] --imports (extracted)--> stat [referência não resolvida]
- src/archivia/copy_test.py [src/archivia/copy_test.py:L1-L162] --imports (extracted)--> typing [referência não resolvida]
- src/archivia/copy_test.py [src/archivia/copy_test.py:L1-L162] --imports (extracted)--> uuid [referência não resolvida]
- src/archivia/copy_test.py#_copy_locked [src/archivia/copy_test.py:L68-L161] --calls (extracted)--> src/archivia/copy_test.py#_hash_descriptor [src/archivia/copy_test.py:L25-L30]
- src/archivia/copy_test.py#_copy_locked [src/archivia/copy_test.py:L68-L161] --calls (inferred)--> src/archivia/planner.py#propose_moves [src/archivia/planner.py:L24-L114]
- src/archivia/copy_test.py#copy_verified_fixture [src/archivia/copy_test.py:L33-L65] --calls (extracted)--> src/archivia/copy_test.py#_copy_locked [src/archivia/copy_test.py:L68-L161]
- src/archivia/copy_test.py#copy_verified_fixture [src/archivia/copy_test.py:L33-L65] --calls (inferred)--> src/archivia/executor.py#_exclusive_fixture_lock [src/archivia/executor.py:L60-L87]
- src/archivia/copy_test.py#copy_verified_fixture [src/archivia/copy_test.py:L33-L65] --calls (inferred)--> src/archivia/executor.py#_inside_runtime [src/archivia/executor.py:L34-L43]
- src/archivia/copy_test.py#copy_verified_fixture [src/archivia/copy_test.py:L33-L65] --calls (inferred)--> src/archivia/executor.py#_safe_path [src/archivia/executor.py:L23-L31]

## Relações de entrada

- src/archivia/copy_test.py [src/archivia/copy_test.py:L1-L162] --contains (extracted)--> src/archivia/copy_test.py#_copy_locked [src/archivia/copy_test.py:L68-L161]
- src/archivia/copy_test.py [src/archivia/copy_test.py:L1-L162] --contains (extracted)--> src/archivia/copy_test.py#_hash_descriptor [src/archivia/copy_test.py:L25-L30]
- src/archivia/copy_test.py [src/archivia/copy_test.py:L1-L162] --contains (extracted)--> src/archivia/copy_test.py#copy_verified_fixture [src/archivia/copy_test.py:L33-L65]
- src/archivia/copy_test.py#_copy_locked [src/archivia/copy_test.py:L68-L161] --calls (extracted)--> src/archivia/copy_test.py#_hash_descriptor [src/archivia/copy_test.py:L25-L30]
- src/archivia/copy_test.py#copy_verified_fixture [src/archivia/copy_test.py:L33-L65] --calls (extracted)--> src/archivia/copy_test.py#_copy_locked [src/archivia/copy_test.py:L68-L161]
