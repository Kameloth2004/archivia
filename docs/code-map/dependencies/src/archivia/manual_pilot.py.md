# src/archivia/manual_pilot.py

## Símbolos

- src/archivia/manual_pilot.py [src/archivia/manual_pilot.py:L1-L195]
- src/archivia/manual_pilot.py#ManualCopyPreview [src/archivia/manual_pilot.py:L60-L67]
- src/archivia/manual_pilot.py#_check_plain [src/archivia/manual_pilot.py:L27-L34]
- src/archivia/manual_pilot.py#_journal [src/archivia/manual_pilot.py:L94-L102]
- src/archivia/manual_pilot.py#_read_hash [src/archivia/manual_pilot.py:L37-L56]
- src/archivia/manual_pilot.py#prepare_manual_copy [src/archivia/manual_pilot.py:L105-L194]
- src/archivia/manual_pilot.py#preview_manual_copy [src/archivia/manual_pilot.py:L70-L91]

## Relações de saída

- src/archivia/manual_pilot.py [src/archivia/manual_pilot.py:L1-L195] --contains (extracted)--> src/archivia/manual_pilot.py#ManualCopyPreview [src/archivia/manual_pilot.py:L60-L67]
- src/archivia/manual_pilot.py [src/archivia/manual_pilot.py:L1-L195] --contains (extracted)--> src/archivia/manual_pilot.py#_check_plain [src/archivia/manual_pilot.py:L27-L34]
- src/archivia/manual_pilot.py [src/archivia/manual_pilot.py:L1-L195] --contains (extracted)--> src/archivia/manual_pilot.py#_journal [src/archivia/manual_pilot.py:L94-L102]
- src/archivia/manual_pilot.py [src/archivia/manual_pilot.py:L1-L195] --contains (extracted)--> src/archivia/manual_pilot.py#_read_hash [src/archivia/manual_pilot.py:L37-L56]
- src/archivia/manual_pilot.py [src/archivia/manual_pilot.py:L1-L195] --contains (extracted)--> src/archivia/manual_pilot.py#prepare_manual_copy [src/archivia/manual_pilot.py:L105-L194]
- src/archivia/manual_pilot.py [src/archivia/manual_pilot.py:L1-L195] --contains (extracted)--> src/archivia/manual_pilot.py#preview_manual_copy [src/archivia/manual_pilot.py:L70-L91]
- src/archivia/manual_pilot.py [src/archivia/manual_pilot.py:L1-L195] --imports (extracted)--> .file_identity [referência não resolvida]
- src/archivia/manual_pilot.py [src/archivia/manual_pilot.py:L1-L195] --imports (extracted)--> dataclasses [referência não resolvida]
- src/archivia/manual_pilot.py [src/archivia/manual_pilot.py:L1-L195] --imports (extracted)--> datetime [referência não resolvida]
- src/archivia/manual_pilot.py [src/archivia/manual_pilot.py:L1-L195] --imports (extracted)--> hashlib [referência não resolvida]
- src/archivia/manual_pilot.py [src/archivia/manual_pilot.py:L1-L195] --imports (extracted)--> json [referência não resolvida]
- src/archivia/manual_pilot.py [src/archivia/manual_pilot.py:L1-L195] --imports (extracted)--> os [referência não resolvida]
- src/archivia/manual_pilot.py [src/archivia/manual_pilot.py:L1-L195] --imports (extracted)--> pathlib [referência não resolvida]
- src/archivia/manual_pilot.py [src/archivia/manual_pilot.py:L1-L195] --imports (extracted)--> stat [referência não resolvida]
- src/archivia/manual_pilot.py [src/archivia/manual_pilot.py:L1-L195] --imports (extracted)--> tempfile [referência não resolvida]
- src/archivia/manual_pilot.py [src/archivia/manual_pilot.py:L1-L195] --imports (extracted)--> uuid [referência não resolvida]
- src/archivia/manual_pilot.py#_read_hash [src/archivia/manual_pilot.py:L37-L56] --calls (inferred)--> src/archivia/file_identity.py#file_identity [src/archivia/file_identity.py:L11-L13]
- src/archivia/manual_pilot.py#prepare_manual_copy [src/archivia/manual_pilot.py:L105-L194] --calls (extracted)--> src/archivia/manual_pilot.py#_check_plain [src/archivia/manual_pilot.py:L27-L34]
- src/archivia/manual_pilot.py#prepare_manual_copy [src/archivia/manual_pilot.py:L105-L194] --calls (extracted)--> src/archivia/manual_pilot.py#_journal [src/archivia/manual_pilot.py:L94-L102]
- src/archivia/manual_pilot.py#prepare_manual_copy [src/archivia/manual_pilot.py:L105-L194] --calls (extracted)--> src/archivia/manual_pilot.py#_read_hash [src/archivia/manual_pilot.py:L37-L56]
- src/archivia/manual_pilot.py#prepare_manual_copy [src/archivia/manual_pilot.py:L105-L194] --calls (extracted)--> src/archivia/manual_pilot.py#preview_manual_copy [src/archivia/manual_pilot.py:L70-L91]
- src/archivia/manual_pilot.py#prepare_manual_copy [src/archivia/manual_pilot.py:L105-L194] --calls (inferred)--> src/archivia/file_identity.py#file_identity [src/archivia/file_identity.py:L11-L13]
- src/archivia/manual_pilot.py#preview_manual_copy [src/archivia/manual_pilot.py:L70-L91] --calls (extracted)--> src/archivia/manual_pilot.py#ManualCopyPreview [src/archivia/manual_pilot.py:L60-L67]
- src/archivia/manual_pilot.py#preview_manual_copy [src/archivia/manual_pilot.py:L70-L91] --calls (extracted)--> src/archivia/manual_pilot.py#_check_plain [src/archivia/manual_pilot.py:L27-L34]

## Relações de entrada

- src/archivia/manual_pilot.py [src/archivia/manual_pilot.py:L1-L195] --contains (extracted)--> src/archivia/manual_pilot.py#ManualCopyPreview [src/archivia/manual_pilot.py:L60-L67]
- src/archivia/manual_pilot.py [src/archivia/manual_pilot.py:L1-L195] --contains (extracted)--> src/archivia/manual_pilot.py#_check_plain [src/archivia/manual_pilot.py:L27-L34]
- src/archivia/manual_pilot.py [src/archivia/manual_pilot.py:L1-L195] --contains (extracted)--> src/archivia/manual_pilot.py#_journal [src/archivia/manual_pilot.py:L94-L102]
- src/archivia/manual_pilot.py [src/archivia/manual_pilot.py:L1-L195] --contains (extracted)--> src/archivia/manual_pilot.py#_read_hash [src/archivia/manual_pilot.py:L37-L56]
- src/archivia/manual_pilot.py [src/archivia/manual_pilot.py:L1-L195] --contains (extracted)--> src/archivia/manual_pilot.py#prepare_manual_copy [src/archivia/manual_pilot.py:L105-L194]
- src/archivia/manual_pilot.py [src/archivia/manual_pilot.py:L1-L195] --contains (extracted)--> src/archivia/manual_pilot.py#preview_manual_copy [src/archivia/manual_pilot.py:L70-L91]
- src/archivia/manual_pilot.py#prepare_manual_copy [src/archivia/manual_pilot.py:L105-L194] --calls (extracted)--> src/archivia/manual_pilot.py#_check_plain [src/archivia/manual_pilot.py:L27-L34]
- src/archivia/manual_pilot.py#prepare_manual_copy [src/archivia/manual_pilot.py:L105-L194] --calls (extracted)--> src/archivia/manual_pilot.py#_journal [src/archivia/manual_pilot.py:L94-L102]
- src/archivia/manual_pilot.py#prepare_manual_copy [src/archivia/manual_pilot.py:L105-L194] --calls (extracted)--> src/archivia/manual_pilot.py#_read_hash [src/archivia/manual_pilot.py:L37-L56]
- src/archivia/manual_pilot.py#prepare_manual_copy [src/archivia/manual_pilot.py:L105-L194] --calls (extracted)--> src/archivia/manual_pilot.py#preview_manual_copy [src/archivia/manual_pilot.py:L70-L91]
- src/archivia/manual_pilot.py#preview_manual_copy [src/archivia/manual_pilot.py:L70-L91] --calls (extracted)--> src/archivia/manual_pilot.py#ManualCopyPreview [src/archivia/manual_pilot.py:L60-L67]
- src/archivia/manual_pilot.py#preview_manual_copy [src/archivia/manual_pilot.py:L70-L91] --calls (extracted)--> src/archivia/manual_pilot.py#_check_plain [src/archivia/manual_pilot.py:L27-L34]
