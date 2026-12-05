# src/archivia/restoration_preview.py

## Símbolos

- src/archivia/restoration_preview.py [src/archivia/restoration_preview.py:L1-L22]
- src/archivia/restoration_preview.py#PreviewRequests [src/archivia/restoration_preview.py:L4-L21]
- src/archivia/restoration_preview.py#PreviewRequests.__init__ [src/archivia/restoration_preview.py:L5-L7]
- src/archivia/restoration_preview.py#PreviewRequests.accepts [src/archivia/restoration_preview.py:L20-L21]
- src/archivia/restoration_preview.py#PreviewRequests.invalidate [src/archivia/restoration_preview.py:L9-L11]
- src/archivia/restoration_preview.py#PreviewRequests.request [src/archivia/restoration_preview.py:L13-L14]
- src/archivia/restoration_preview.py#PreviewRequests.take [src/archivia/restoration_preview.py:L16-L18]

## Relações de saída

- src/archivia/restoration_preview.py [src/archivia/restoration_preview.py:L1-L22] --contains (extracted)--> src/archivia/restoration_preview.py#PreviewRequests [src/archivia/restoration_preview.py:L4-L21]
- src/archivia/restoration_preview.py#PreviewRequests [src/archivia/restoration_preview.py:L4-L21] --contains (extracted)--> src/archivia/restoration_preview.py#PreviewRequests.__init__ [src/archivia/restoration_preview.py:L5-L7]
- src/archivia/restoration_preview.py#PreviewRequests [src/archivia/restoration_preview.py:L4-L21] --contains (extracted)--> src/archivia/restoration_preview.py#PreviewRequests.accepts [src/archivia/restoration_preview.py:L20-L21]
- src/archivia/restoration_preview.py#PreviewRequests [src/archivia/restoration_preview.py:L4-L21] --contains (extracted)--> src/archivia/restoration_preview.py#PreviewRequests.invalidate [src/archivia/restoration_preview.py:L9-L11]
- src/archivia/restoration_preview.py#PreviewRequests [src/archivia/restoration_preview.py:L4-L21] --contains (extracted)--> src/archivia/restoration_preview.py#PreviewRequests.request [src/archivia/restoration_preview.py:L13-L14]
- src/archivia/restoration_preview.py#PreviewRequests [src/archivia/restoration_preview.py:L4-L21] --contains (extracted)--> src/archivia/restoration_preview.py#PreviewRequests.take [src/archivia/restoration_preview.py:L16-L18]

## Relações de entrada

- src/archivia/gui_restoration.py#RestorationDialog.__init__ [src/archivia/gui_restoration.py:L250-L672] --calls (inferred)--> src/archivia/restoration_preview.py#PreviewRequests [src/archivia/restoration_preview.py:L4-L21]
- src/archivia/gui_restoration.py#RestorationDialog._invalidate_pending [src/archivia/gui_restoration.py:L1666-L1679] --calls (inferred)--> src/archivia/restoration_preview.py#PreviewRequests.invalidate [src/archivia/restoration_preview.py:L9-L11]
- src/archivia/gui_restoration.py#RestorationDialog._parameter_changed [src/archivia/gui_restoration.py:L1638-L1652] --calls (inferred)--> src/archivia/restoration_preview.py#PreviewRequests.invalidate [src/archivia/restoration_preview.py:L9-L11]
- src/archivia/gui_restoration.py#RestorationDialog._parameter_changed [src/archivia/gui_restoration.py:L1638-L1652] --calls (inferred)--> src/archivia/restoration_preview.py#PreviewRequests.request [src/archivia/restoration_preview.py:L13-L14]
- src/archivia/gui_restoration.py#RestorationDialog._preview [src/archivia/gui_restoration.py:L1792-L1870] --calls (inferred)--> src/archivia/restoration_preview.py#PreviewRequests.invalidate [src/archivia/restoration_preview.py:L9-L11]
- src/archivia/gui_restoration.py#RestorationDialog._preview [src/archivia/gui_restoration.py:L1792-L1870] --calls (inferred)--> src/archivia/restoration_preview.py#PreviewRequests.take [src/archivia/restoration_preview.py:L16-L18]
- src/archivia/gui_restoration.py#RestorationDialog._preview.receive [src/archivia/gui_restoration.py:L1867-L1869] --calls (inferred)--> src/archivia/restoration_preview.py#PreviewRequests.accepts [src/archivia/restoration_preview.py:L20-L21]
- src/archivia/gui_restoration.py#RestorationDialog._run_kandinsky [src/archivia/gui_restoration.py:L881-L940] --calls (inferred)--> src/archivia/restoration_preview.py#PreviewRequests.invalidate [src/archivia/restoration_preview.py:L9-L11]
- src/archivia/gui_restoration.py#RestorationDialog._run_live_preview [src/archivia/gui_restoration.py:L1654-L1664] --calls (inferred)--> src/archivia/restoration_preview.py#PreviewRequests.invalidate [src/archivia/restoration_preview.py:L9-L11]
- src/archivia/gui_restoration.py#RestorationDialog.reject [src/archivia/gui_restoration.py:L2152-L2156] --calls (inferred)--> src/archivia/restoration_preview.py#PreviewRequests.invalidate [src/archivia/restoration_preview.py:L9-L11]
- src/archivia/restoration_preview.py [src/archivia/restoration_preview.py:L1-L22] --contains (extracted)--> src/archivia/restoration_preview.py#PreviewRequests [src/archivia/restoration_preview.py:L4-L21]
- src/archivia/restoration_preview.py#PreviewRequests [src/archivia/restoration_preview.py:L4-L21] --contains (extracted)--> src/archivia/restoration_preview.py#PreviewRequests.__init__ [src/archivia/restoration_preview.py:L5-L7]
- src/archivia/restoration_preview.py#PreviewRequests [src/archivia/restoration_preview.py:L4-L21] --contains (extracted)--> src/archivia/restoration_preview.py#PreviewRequests.accepts [src/archivia/restoration_preview.py:L20-L21]
- src/archivia/restoration_preview.py#PreviewRequests [src/archivia/restoration_preview.py:L4-L21] --contains (extracted)--> src/archivia/restoration_preview.py#PreviewRequests.invalidate [src/archivia/restoration_preview.py:L9-L11]
- src/archivia/restoration_preview.py#PreviewRequests [src/archivia/restoration_preview.py:L4-L21] --contains (extracted)--> src/archivia/restoration_preview.py#PreviewRequests.request [src/archivia/restoration_preview.py:L13-L14]
- src/archivia/restoration_preview.py#PreviewRequests [src/archivia/restoration_preview.py:L4-L21] --contains (extracted)--> src/archivia/restoration_preview.py#PreviewRequests.take [src/archivia/restoration_preview.py:L16-L18]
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
