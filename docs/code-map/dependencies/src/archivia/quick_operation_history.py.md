# src/archivia/quick_operation_history.py

## Símbolos

- src/archivia/quick_operation_history.py [src/archivia/quick_operation_history.py:L1-L52]
- src/archivia/quick_operation_history.py#begin_operation [src/archivia/quick_operation_history.py:L10-L23]
- src/archivia/quick_operation_history.py#finish_operation [src/archivia/quick_operation_history.py:L26-L29]
- src/archivia/quick_operation_history.py#operation_detail [src/archivia/quick_operation_history.py:L42-L51]
- src/archivia/quick_operation_history.py#operation_history [src/archivia/quick_operation_history.py:L32-L39]

## Relações de saída

- src/archivia/quick_operation_history.py [src/archivia/quick_operation_history.py:L1-L52] --contains (extracted)--> src/archivia/quick_operation_history.py#begin_operation [src/archivia/quick_operation_history.py:L10-L23]
- src/archivia/quick_operation_history.py [src/archivia/quick_operation_history.py:L1-L52] --contains (extracted)--> src/archivia/quick_operation_history.py#finish_operation [src/archivia/quick_operation_history.py:L26-L29]
- src/archivia/quick_operation_history.py [src/archivia/quick_operation_history.py:L1-L52] --contains (extracted)--> src/archivia/quick_operation_history.py#operation_detail [src/archivia/quick_operation_history.py:L42-L51]
- src/archivia/quick_operation_history.py [src/archivia/quick_operation_history.py:L1-L52] --contains (extracted)--> src/archivia/quick_operation_history.py#operation_history [src/archivia/quick_operation_history.py:L32-L39]
- src/archivia/quick_operation_history.py [src/archivia/quick_operation_history.py:L1-L52] --imports (extracted)--> contextlib [referência não resolvida]
- src/archivia/quick_operation_history.py [src/archivia/quick_operation_history.py:L1-L52] --imports (extracted)--> datetime [referência não resolvida]
- src/archivia/quick_operation_history.py [src/archivia/quick_operation_history.py:L1-L52] --imports (extracted)--> json [referência não resolvida]
- src/archivia/quick_operation_history.py [src/archivia/quick_operation_history.py:L1-L52] --imports (extracted)--> pathlib [referência não resolvida]
- src/archivia/quick_operation_history.py [src/archivia/quick_operation_history.py:L1-L52] --imports (extracted)--> sqlite3 [referência não resolvida]
- src/archivia/quick_operation_history.py [src/archivia/quick_operation_history.py:L1-L52] --imports (extracted)--> uuid [referência não resolvida]

## Relações de entrada

- src/archivia/quick_operation_history.py [src/archivia/quick_operation_history.py:L1-L52] --contains (extracted)--> src/archivia/quick_operation_history.py#begin_operation [src/archivia/quick_operation_history.py:L10-L23]
- src/archivia/quick_operation_history.py [src/archivia/quick_operation_history.py:L1-L52] --contains (extracted)--> src/archivia/quick_operation_history.py#finish_operation [src/archivia/quick_operation_history.py:L26-L29]
- src/archivia/quick_operation_history.py [src/archivia/quick_operation_history.py:L1-L52] --contains (extracted)--> src/archivia/quick_operation_history.py#operation_detail [src/archivia/quick_operation_history.py:L42-L51]
- src/archivia/quick_operation_history.py [src/archivia/quick_operation_history.py:L1-L52] --contains (extracted)--> src/archivia/quick_operation_history.py#operation_history [src/archivia/quick_operation_history.py:L32-L39]
- src/archivia/quick_organization.py#QuickOrganization.execute.operation [src/archivia/quick_organization.py:L202-L222] --calls (inferred)--> src/archivia/quick_operation_history.py#begin_operation [src/archivia/quick_operation_history.py:L10-L23]
- src/archivia/quick_organization.py#QuickOrganization.execute.operation [src/archivia/quick_organization.py:L202-L222] --calls (inferred)--> src/archivia/quick_operation_history.py#finish_operation [src/archivia/quick_operation_history.py:L26-L29]
- src/archivia/quick_organization.py#QuickOrganization.inspectHistory [src/archivia/quick_organization.py:L235-L237] --calls (inferred)--> src/archivia/quick_operation_history.py#operation_detail [src/archivia/quick_operation_history.py:L42-L51]
- src/archivia/quick_organization.py#QuickOrganization.loadHistory [src/archivia/quick_organization.py:L231-L232] --calls (inferred)--> src/archivia/quick_operation_history.py#operation_history [src/archivia/quick_operation_history.py:L32-L39]
