# scripts/profile_native_restoration.py

## Símbolos

- scripts/profile_native_restoration.py [scripts/profile_native_restoration.py:L1-L79]
- scripts/profile_native_restoration.py#main [scripts/profile_native_restoration.py:L12-L74]
- scripts/profile_native_restoration.py#main.operation [scripts/profile_native_restoration.py:L54-L56]

## Relações de saída

- scripts/profile_native_restoration.py [scripts/profile_native_restoration.py:L1-L79] --calls (extracted)--> scripts/profile_native_restoration.py#main [scripts/profile_native_restoration.py:L12-L74]
- scripts/profile_native_restoration.py [scripts/profile_native_restoration.py:L1-L79] --contains (extracted)--> scripts/profile_native_restoration.py#main [scripts/profile_native_restoration.py:L12-L74]
- scripts/profile_native_restoration.py [scripts/profile_native_restoration.py:L1-L79] --imports (extracted)--> PIL [referência não resolvida]
- scripts/profile_native_restoration.py [scripts/profile_native_restoration.py:L1-L79] --imports (extracted)--> archivia.native_bridge [referência não resolvida]
- scripts/profile_native_restoration.py [scripts/profile_native_restoration.py:L1-L79] --imports (extracted)--> archivia.performance_profiler [referência não resolvida]
- scripts/profile_native_restoration.py [scripts/profile_native_restoration.py:L1-L79] --imports (extracted)--> archivia.restoration_band_correct_local [referência não resolvida]
- scripts/profile_native_restoration.py [scripts/profile_native_restoration.py:L1-L79] --imports (extracted)--> archivia.restoration_band_correct_profile [referência não resolvida]
- scripts/profile_native_restoration.py [scripts/profile_native_restoration.py:L1-L79] --imports (extracted)--> argparse [referência não resolvida]
- scripts/profile_native_restoration.py [scripts/profile_native_restoration.py:L1-L79] --imports (extracted)--> pathlib [referência não resolvida]
- scripts/profile_native_restoration.py [scripts/profile_native_restoration.py:L1-L79] --imports (extracted)--> platform [referência não resolvida]
- scripts/profile_native_restoration.py#main [scripts/profile_native_restoration.py:L12-L74] --calls (inferred)--> src/archivia/native_bridge.py#native_available [src/archivia/native_bridge.py:L7-L8]
- scripts/profile_native_restoration.py#main [scripts/profile_native_restoration.py:L12-L74] --calls (inferred)--> src/archivia/performance_profiler.py#PerformanceProfiler [src/archivia/performance_profiler.py:L12-L61]
- scripts/profile_native_restoration.py#main [scripts/profile_native_restoration.py:L12-L74] --calls (inferred)--> src/archivia/performance_profiler.py#PerformanceProfiler.run [src/archivia/performance_profiler.py:L28-L61]
- scripts/profile_native_restoration.py#main [scripts/profile_native_restoration.py:L12-L74] --calls (inferred)--> src/archivia/performance_profiler.py#write_profile_json [src/archivia/performance_profiler.py:L64-L68]
- scripts/profile_native_restoration.py#main [scripts/profile_native_restoration.py:L12-L74] --contains (extracted)--> scripts/profile_native_restoration.py#main.operation [scripts/profile_native_restoration.py:L54-L56]
- scripts/profile_native_restoration.py#main.operation [scripts/profile_native_restoration.py:L54-L56] --calls (inferred)--> src/archivia/performance_profiler.py#PerformanceProfiler.stage [src/archivia/performance_profiler.py:L19-L26]

## Relações de entrada

- scripts/profile_native_restoration.py [scripts/profile_native_restoration.py:L1-L79] --calls (extracted)--> scripts/profile_native_restoration.py#main [scripts/profile_native_restoration.py:L12-L74]
- scripts/profile_native_restoration.py [scripts/profile_native_restoration.py:L1-L79] --contains (extracted)--> scripts/profile_native_restoration.py#main [scripts/profile_native_restoration.py:L12-L74]
- scripts/profile_native_restoration.py#main [scripts/profile_native_restoration.py:L12-L74] --contains (extracted)--> scripts/profile_native_restoration.py#main.operation [scripts/profile_native_restoration.py:L54-L56]
