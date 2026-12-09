# tests/test_native_bridge.py

## Símbolos

- tests/test_native_bridge.py [tests/test_native_bridge.py:L1-L44]
- tests/test_native_bridge.py#NativeBridgeTests [tests/test_native_bridge.py:L10-L43]
- tests/test_native_bridge.py#NativeBridgeTests.args [tests/test_native_bridge.py:L11-L17]
- tests/test_native_bridge.py#NativeBridgeTests.test_fallback [tests/test_native_bridge.py:L19-L25]
- tests/test_native_bridge.py#NativeBridgeTests.test_native_parity [tests/test_native_bridge.py:L27-L35]
- tests/test_native_bridge.py#NativeBridgeTests.test_native_rejects_invalid_indices [tests/test_native_bridge.py:L37-L43]

## Relações de saída

- tests/test_native_bridge.py [tests/test_native_bridge.py:L1-L44] --contains (extracted)--> tests/test_native_bridge.py#NativeBridgeTests [tests/test_native_bridge.py:L10-L43]
- tests/test_native_bridge.py [tests/test_native_bridge.py:L1-L44] --imports (extracted)--> archivia [referência não resolvida]
- tests/test_native_bridge.py [tests/test_native_bridge.py:L1-L44] --imports (extracted)--> archivia.restoration_band_correct_local [referência não resolvida]
- tests/test_native_bridge.py [tests/test_native_bridge.py:L1-L44] --imports (extracted)--> unittest [referência não resolvida]
- tests/test_native_bridge.py [tests/test_native_bridge.py:L1-L44] --imports (extracted)--> unittest.mock [referência não resolvida]
- tests/test_native_bridge.py#NativeBridgeTests [tests/test_native_bridge.py:L10-L43] --contains (extracted)--> tests/test_native_bridge.py#NativeBridgeTests.args [tests/test_native_bridge.py:L11-L17]
- tests/test_native_bridge.py#NativeBridgeTests [tests/test_native_bridge.py:L10-L43] --contains (extracted)--> tests/test_native_bridge.py#NativeBridgeTests.test_fallback [tests/test_native_bridge.py:L19-L25]
- tests/test_native_bridge.py#NativeBridgeTests [tests/test_native_bridge.py:L10-L43] --contains (extracted)--> tests/test_native_bridge.py#NativeBridgeTests.test_native_parity [tests/test_native_bridge.py:L27-L35]
- tests/test_native_bridge.py#NativeBridgeTests [tests/test_native_bridge.py:L10-L43] --contains (extracted)--> tests/test_native_bridge.py#NativeBridgeTests.test_native_rejects_invalid_indices [tests/test_native_bridge.py:L37-L43]
- tests/test_native_bridge.py#NativeBridgeTests.args [tests/test_native_bridge.py:L11-L17] --calls (inferred)--> src/archivia/restoration_band_correct_local.py#_axis_weights [src/archivia/restoration_band_correct_local.py:L24-L30]
- tests/test_native_bridge.py#NativeBridgeTests.test_fallback [tests/test_native_bridge.py:L19-L25] --calls (extracted)--> tests/test_native_bridge.py#NativeBridgeTests.args [tests/test_native_bridge.py:L11-L17]
- tests/test_native_bridge.py#NativeBridgeTests.test_native_parity [tests/test_native_bridge.py:L27-L35] --calls (extracted)--> tests/test_native_bridge.py#NativeBridgeTests.args [tests/test_native_bridge.py:L11-L17]
- tests/test_native_bridge.py#NativeBridgeTests.test_native_rejects_invalid_indices [tests/test_native_bridge.py:L37-L43] --calls (extracted)--> tests/test_native_bridge.py#NativeBridgeTests.args [tests/test_native_bridge.py:L11-L17]

## Relações de entrada

- tests/test_native_bridge.py [tests/test_native_bridge.py:L1-L44] --contains (extracted)--> tests/test_native_bridge.py#NativeBridgeTests [tests/test_native_bridge.py:L10-L43]
- tests/test_native_bridge.py#NativeBridgeTests [tests/test_native_bridge.py:L10-L43] --contains (extracted)--> tests/test_native_bridge.py#NativeBridgeTests.args [tests/test_native_bridge.py:L11-L17]
- tests/test_native_bridge.py#NativeBridgeTests [tests/test_native_bridge.py:L10-L43] --contains (extracted)--> tests/test_native_bridge.py#NativeBridgeTests.test_fallback [tests/test_native_bridge.py:L19-L25]
- tests/test_native_bridge.py#NativeBridgeTests [tests/test_native_bridge.py:L10-L43] --contains (extracted)--> tests/test_native_bridge.py#NativeBridgeTests.test_native_parity [tests/test_native_bridge.py:L27-L35]
- tests/test_native_bridge.py#NativeBridgeTests [tests/test_native_bridge.py:L10-L43] --contains (extracted)--> tests/test_native_bridge.py#NativeBridgeTests.test_native_rejects_invalid_indices [tests/test_native_bridge.py:L37-L43]
- tests/test_native_bridge.py#NativeBridgeTests.test_fallback [tests/test_native_bridge.py:L19-L25] --calls (extracted)--> tests/test_native_bridge.py#NativeBridgeTests.args [tests/test_native_bridge.py:L11-L17]
- tests/test_native_bridge.py#NativeBridgeTests.test_native_parity [tests/test_native_bridge.py:L27-L35] --calls (extracted)--> tests/test_native_bridge.py#NativeBridgeTests.args [tests/test_native_bridge.py:L11-L17]
- tests/test_native_bridge.py#NativeBridgeTests.test_native_rejects_invalid_indices [tests/test_native_bridge.py:L37-L43] --calls (extracted)--> tests/test_native_bridge.py#NativeBridgeTests.args [tests/test_native_bridge.py:L11-L17]
