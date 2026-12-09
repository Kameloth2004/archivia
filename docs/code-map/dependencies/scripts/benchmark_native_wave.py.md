# scripts/benchmark_native_wave.py

## Símbolos

- scripts/benchmark_native_wave.py [scripts/benchmark_native_wave.py:L1-L34]
- scripts/benchmark_native_wave.py#main [scripts/benchmark_native_wave.py:L8-L30]

## Relações de saída

- scripts/benchmark_native_wave.py [scripts/benchmark_native_wave.py:L1-L34] --calls (extracted)--> scripts/benchmark_native_wave.py#main [scripts/benchmark_native_wave.py:L8-L30]
- scripts/benchmark_native_wave.py [scripts/benchmark_native_wave.py:L1-L34] --contains (extracted)--> scripts/benchmark_native_wave.py#main [scripts/benchmark_native_wave.py:L8-L30]
- scripts/benchmark_native_wave.py [scripts/benchmark_native_wave.py:L1-L34] --imports (extracted)--> archivia.native_bridge [referência não resolvida]
- scripts/benchmark_native_wave.py [scripts/benchmark_native_wave.py:L1-L34] --imports (extracted)--> archivia.restoration_band_correct_local [referência não resolvida]
- scripts/benchmark_native_wave.py [scripts/benchmark_native_wave.py:L1-L34] --imports (extracted)--> statistics [referência não resolvida]
- scripts/benchmark_native_wave.py [scripts/benchmark_native_wave.py:L1-L34] --imports (extracted)--> time [referência não resolvida]
- scripts/benchmark_native_wave.py#main [scripts/benchmark_native_wave.py:L8-L30] --calls (inferred)--> src/archivia/native_bridge.py#native_available [src/archivia/native_bridge.py:L7-L8]
- scripts/benchmark_native_wave.py#main [scripts/benchmark_native_wave.py:L8-L30] --calls (inferred)--> src/archivia/native_bridge.py#wave [src/archivia/native_bridge.py:L19-L28]
- scripts/benchmark_native_wave.py#main [scripts/benchmark_native_wave.py:L8-L30] --calls (inferred)--> src/archivia/restoration_band_correct_local.py#_axis_weights [src/archivia/restoration_band_correct_local.py:L24-L30]

## Relações de entrada

- scripts/benchmark_native_wave.py [scripts/benchmark_native_wave.py:L1-L34] --calls (extracted)--> scripts/benchmark_native_wave.py#main [scripts/benchmark_native_wave.py:L8-L30]
- scripts/benchmark_native_wave.py [scripts/benchmark_native_wave.py:L1-L34] --contains (extracted)--> scripts/benchmark_native_wave.py#main [scripts/benchmark_native_wave.py:L8-L30]
