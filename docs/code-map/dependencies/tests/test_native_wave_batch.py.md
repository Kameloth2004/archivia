# tests/test_native_wave_batch.py

## Símbolos

- tests/test_native_wave_batch.py [tests/test_native_wave_batch.py:L1-L57]
- tests/test_native_wave_batch.py#NativeWaveBatchTests [tests/test_native_wave_batch.py:L11-L56]
- tests/test_native_wave_batch.py#NativeWaveBatchTests.args [tests/test_native_wave_batch.py:L12-L19]
- tests/test_native_wave_batch.py#NativeWaveBatchTests.test_exact_single_native_parity [tests/test_native_wave_batch.py:L32-L46]
- tests/test_native_wave_batch.py#NativeWaveBatchTests.test_invalid_inputs [tests/test_native_wave_batch.py:L48-L56]
- tests/test_native_wave_batch.py#NativeWaveBatchTests.test_numpy_reference_and_fallback [tests/test_native_wave_batch.py:L21-L30]

## Relações de saída

- tests/test_native_wave_batch.py [tests/test_native_wave_batch.py:L1-L57] --contains (extracted)--> tests/test_native_wave_batch.py#NativeWaveBatchTests [tests/test_native_wave_batch.py:L11-L56]
- tests/test_native_wave_batch.py [tests/test_native_wave_batch.py:L1-L57] --imports (extracted)--> archivia [referência não resolvida]
- tests/test_native_wave_batch.py [tests/test_native_wave_batch.py:L1-L57] --imports (extracted)--> archivia.restoration_band_correct_local [referência não resolvida]
- tests/test_native_wave_batch.py [tests/test_native_wave_batch.py:L1-L57] --imports (extracted)--> unittest [referência não resolvida]
- tests/test_native_wave_batch.py [tests/test_native_wave_batch.py:L1-L57] --imports (extracted)--> unittest.mock [referência não resolvida]
- tests/test_native_wave_batch.py#NativeWaveBatchTests [tests/test_native_wave_batch.py:L11-L56] --contains (extracted)--> tests/test_native_wave_batch.py#NativeWaveBatchTests.args [tests/test_native_wave_batch.py:L12-L19]
- tests/test_native_wave_batch.py#NativeWaveBatchTests [tests/test_native_wave_batch.py:L11-L56] --contains (extracted)--> tests/test_native_wave_batch.py#NativeWaveBatchTests.test_exact_single_native_parity [tests/test_native_wave_batch.py:L32-L46]
- tests/test_native_wave_batch.py#NativeWaveBatchTests [tests/test_native_wave_batch.py:L11-L56] --contains (extracted)--> tests/test_native_wave_batch.py#NativeWaveBatchTests.test_invalid_inputs [tests/test_native_wave_batch.py:L48-L56]
- tests/test_native_wave_batch.py#NativeWaveBatchTests [tests/test_native_wave_batch.py:L11-L56] --contains (extracted)--> tests/test_native_wave_batch.py#NativeWaveBatchTests.test_numpy_reference_and_fallback [tests/test_native_wave_batch.py:L21-L30]
- tests/test_native_wave_batch.py#NativeWaveBatchTests.args [tests/test_native_wave_batch.py:L12-L19] --calls (inferred)--> src/archivia/restoration_band_correct_local.py#_axis_weights [src/archivia/restoration_band_correct_local.py:L24-L30]
- tests/test_native_wave_batch.py#NativeWaveBatchTests.test_exact_single_native_parity [tests/test_native_wave_batch.py:L32-L46] --calls (extracted)--> tests/test_native_wave_batch.py#NativeWaveBatchTests.args [tests/test_native_wave_batch.py:L12-L19]
- tests/test_native_wave_batch.py#NativeWaveBatchTests.test_invalid_inputs [tests/test_native_wave_batch.py:L48-L56] --calls (extracted)--> tests/test_native_wave_batch.py#NativeWaveBatchTests.args [tests/test_native_wave_batch.py:L12-L19]
- tests/test_native_wave_batch.py#NativeWaveBatchTests.test_numpy_reference_and_fallback [tests/test_native_wave_batch.py:L21-L30] --calls (extracted)--> tests/test_native_wave_batch.py#NativeWaveBatchTests.args [tests/test_native_wave_batch.py:L12-L19]

## Relações de entrada

- tests/test_native_wave_batch.py [tests/test_native_wave_batch.py:L1-L57] --contains (extracted)--> tests/test_native_wave_batch.py#NativeWaveBatchTests [tests/test_native_wave_batch.py:L11-L56]
- tests/test_native_wave_batch.py#NativeWaveBatchTests [tests/test_native_wave_batch.py:L11-L56] --contains (extracted)--> tests/test_native_wave_batch.py#NativeWaveBatchTests.args [tests/test_native_wave_batch.py:L12-L19]
- tests/test_native_wave_batch.py#NativeWaveBatchTests [tests/test_native_wave_batch.py:L11-L56] --contains (extracted)--> tests/test_native_wave_batch.py#NativeWaveBatchTests.test_exact_single_native_parity [tests/test_native_wave_batch.py:L32-L46]
- tests/test_native_wave_batch.py#NativeWaveBatchTests [tests/test_native_wave_batch.py:L11-L56] --contains (extracted)--> tests/test_native_wave_batch.py#NativeWaveBatchTests.test_invalid_inputs [tests/test_native_wave_batch.py:L48-L56]
- tests/test_native_wave_batch.py#NativeWaveBatchTests [tests/test_native_wave_batch.py:L11-L56] --contains (extracted)--> tests/test_native_wave_batch.py#NativeWaveBatchTests.test_numpy_reference_and_fallback [tests/test_native_wave_batch.py:L21-L30]
- tests/test_native_wave_batch.py#NativeWaveBatchTests.test_exact_single_native_parity [tests/test_native_wave_batch.py:L32-L46] --calls (extracted)--> tests/test_native_wave_batch.py#NativeWaveBatchTests.args [tests/test_native_wave_batch.py:L12-L19]
- tests/test_native_wave_batch.py#NativeWaveBatchTests.test_invalid_inputs [tests/test_native_wave_batch.py:L48-L56] --calls (extracted)--> tests/test_native_wave_batch.py#NativeWaveBatchTests.args [tests/test_native_wave_batch.py:L12-L19]
- tests/test_native_wave_batch.py#NativeWaveBatchTests.test_numpy_reference_and_fallback [tests/test_native_wave_batch.py:L21-L30] --calls (extracted)--> tests/test_native_wave_batch.py#NativeWaveBatchTests.args [tests/test_native_wave_batch.py:L12-L19]
