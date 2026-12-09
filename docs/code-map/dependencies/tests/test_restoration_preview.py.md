# tests/test_restoration_preview.py

## Símbolos

- tests/test_restoration_preview.py [tests/test_restoration_preview.py:L1-L46]
- tests/test_restoration_preview.py#PreviewTests [tests/test_restoration_preview.py:L7-L45]
- tests/test_restoration_preview.py#PreviewTests.test_cancel_invalidates_running_and_queued [tests/test_restoration_preview.py:L20-L27]
- tests/test_restoration_preview.py#PreviewTests.test_latest_request_wins [tests/test_restoration_preview.py:L8-L18]
- tests/test_restoration_preview.py#PreviewTests.test_preview_does_not_accumulate [tests/test_restoration_preview.py:L29-L45]

## Relações de saída

- tests/test_restoration_preview.py [tests/test_restoration_preview.py:L1-L46] --contains (extracted)--> tests/test_restoration_preview.py#PreviewTests [tests/test_restoration_preview.py:L7-L45]
- tests/test_restoration_preview.py [tests/test_restoration_preview.py:L1-L46] --imports (extracted)--> archivia.restoration_preview [referência não resolvida]
- tests/test_restoration_preview.py [tests/test_restoration_preview.py:L1-L46] --imports (extracted)--> archivia.restoration_session [referência não resolvida]
- tests/test_restoration_preview.py [tests/test_restoration_preview.py:L1-L46] --imports (extracted)--> unittest [referência não resolvida]
- tests/test_restoration_preview.py#PreviewTests [tests/test_restoration_preview.py:L7-L45] --contains (extracted)--> tests/test_restoration_preview.py#PreviewTests.test_cancel_invalidates_running_and_queued [tests/test_restoration_preview.py:L20-L27]
- tests/test_restoration_preview.py#PreviewTests [tests/test_restoration_preview.py:L7-L45] --contains (extracted)--> tests/test_restoration_preview.py#PreviewTests.test_latest_request_wins [tests/test_restoration_preview.py:L8-L18]
- tests/test_restoration_preview.py#PreviewTests [tests/test_restoration_preview.py:L7-L45] --contains (extracted)--> tests/test_restoration_preview.py#PreviewTests.test_preview_does_not_accumulate [tests/test_restoration_preview.py:L29-L45]
- tests/test_restoration_preview.py#PreviewTests.test_cancel_invalidates_running_and_queued [tests/test_restoration_preview.py:L20-L27] --calls (inferred)--> src/archivia/restoration_preview.py#PreviewRequests [src/archivia/restoration_preview.py:L4-L21]
- tests/test_restoration_preview.py#PreviewTests.test_cancel_invalidates_running_and_queued [tests/test_restoration_preview.py:L20-L27] --calls (inferred)--> src/archivia/restoration_preview.py#PreviewRequests.accepts [src/archivia/restoration_preview.py:L20-L21]
- tests/test_restoration_preview.py#PreviewTests.test_cancel_invalidates_running_and_queued [tests/test_restoration_preview.py:L20-L27] --calls (inferred)--> src/archivia/restoration_preview.py#PreviewRequests.invalidate [src/archivia/restoration_preview.py:L9-L11]
- tests/test_restoration_preview.py#PreviewTests.test_cancel_invalidates_running_and_queued [tests/test_restoration_preview.py:L20-L27] --calls (inferred)--> src/archivia/restoration_preview.py#PreviewRequests.request [src/archivia/restoration_preview.py:L13-L14]
- tests/test_restoration_preview.py#PreviewTests.test_cancel_invalidates_running_and_queued [tests/test_restoration_preview.py:L20-L27] --calls (inferred)--> src/archivia/restoration_preview.py#PreviewRequests.take [src/archivia/restoration_preview.py:L16-L18]
- tests/test_restoration_preview.py#PreviewTests.test_latest_request_wins [tests/test_restoration_preview.py:L8-L18] --calls (inferred)--> src/archivia/restoration_preview.py#PreviewRequests [src/archivia/restoration_preview.py:L4-L21]
- tests/test_restoration_preview.py#PreviewTests.test_latest_request_wins [tests/test_restoration_preview.py:L8-L18] --calls (inferred)--> src/archivia/restoration_preview.py#PreviewRequests.accepts [src/archivia/restoration_preview.py:L20-L21]
- tests/test_restoration_preview.py#PreviewTests.test_latest_request_wins [tests/test_restoration_preview.py:L8-L18] --calls (inferred)--> src/archivia/restoration_preview.py#PreviewRequests.invalidate [src/archivia/restoration_preview.py:L9-L11]
- tests/test_restoration_preview.py#PreviewTests.test_latest_request_wins [tests/test_restoration_preview.py:L8-L18] --calls (inferred)--> src/archivia/restoration_preview.py#PreviewRequests.request [src/archivia/restoration_preview.py:L13-L14]
- tests/test_restoration_preview.py#PreviewTests.test_latest_request_wins [tests/test_restoration_preview.py:L8-L18] --calls (inferred)--> src/archivia/restoration_preview.py#PreviewRequests.take [src/archivia/restoration_preview.py:L16-L18]
- tests/test_restoration_preview.py#PreviewTests.test_preview_does_not_accumulate [tests/test_restoration_preview.py:L29-L45] --calls (inferred)--> src/archivia/restoration_session.py#RestorationSession [src/archivia/restoration_session.py:L4-L64]
- tests/test_restoration_preview.py#PreviewTests.test_preview_does_not_accumulate [tests/test_restoration_preview.py:L29-L45] --calls (inferred)--> src/archivia/restoration_session.py#RestorationSession.apply [src/archivia/restoration_session.py:L41-L49]
- tests/test_restoration_preview.py#PreviewTests.test_preview_does_not_accumulate [tests/test_restoration_preview.py:L29-L45] --calls (inferred)--> src/archivia/restoration_session.py#RestorationSession.stage [src/archivia/restoration_session.py:L31-L36]
- tests/test_restoration_preview.py#PreviewTests.test_preview_does_not_accumulate [tests/test_restoration_preview.py:L29-L45] --calls (inferred)--> src/archivia/restoration_session.py#RestorationSession.undo [src/archivia/restoration_session.py:L51-L54]

## Relações de entrada

- tests/test_restoration_preview.py [tests/test_restoration_preview.py:L1-L46] --contains (extracted)--> tests/test_restoration_preview.py#PreviewTests [tests/test_restoration_preview.py:L7-L45]
- tests/test_restoration_preview.py#PreviewTests [tests/test_restoration_preview.py:L7-L45] --contains (extracted)--> tests/test_restoration_preview.py#PreviewTests.test_cancel_invalidates_running_and_queued [tests/test_restoration_preview.py:L20-L27]
- tests/test_restoration_preview.py#PreviewTests [tests/test_restoration_preview.py:L7-L45] --contains (extracted)--> tests/test_restoration_preview.py#PreviewTests.test_latest_request_wins [tests/test_restoration_preview.py:L8-L18]
- tests/test_restoration_preview.py#PreviewTests [tests/test_restoration_preview.py:L7-L45] --contains (extracted)--> tests/test_restoration_preview.py#PreviewTests.test_preview_does_not_accumulate [tests/test_restoration_preview.py:L29-L45]
