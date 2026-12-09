# src/archivia/performance_profiler.py

## Símbolos

- src/archivia/performance_profiler.py [src/archivia/performance_profiler.py:L1-L69]
- src/archivia/performance_profiler.py#PerformanceProfiler [src/archivia/performance_profiler.py:L12-L61]
- src/archivia/performance_profiler.py#PerformanceProfiler.__init__ [src/archivia/performance_profiler.py:L14-L16]
- src/archivia/performance_profiler.py#PerformanceProfiler.run [src/archivia/performance_profiler.py:L28-L61]
- src/archivia/performance_profiler.py#PerformanceProfiler.stage [src/archivia/performance_profiler.py:L19-L26]
- src/archivia/performance_profiler.py#write_profile_json [src/archivia/performance_profiler.py:L64-L68]

## Relações de saída

- src/archivia/performance_profiler.py [src/archivia/performance_profiler.py:L1-L69] --contains (extracted)--> src/archivia/performance_profiler.py#PerformanceProfiler [src/archivia/performance_profiler.py:L12-L61]
- src/archivia/performance_profiler.py [src/archivia/performance_profiler.py:L1-L69] --contains (extracted)--> src/archivia/performance_profiler.py#write_profile_json [src/archivia/performance_profiler.py:L64-L68]
- src/archivia/performance_profiler.py [src/archivia/performance_profiler.py:L1-L69] --imports (extracted)--> cProfile [referência não resolvida]
- src/archivia/performance_profiler.py [src/archivia/performance_profiler.py:L1-L69] --imports (extracted)--> contextlib [referência não resolvida]
- src/archivia/performance_profiler.py [src/archivia/performance_profiler.py:L1-L69] --imports (extracted)--> json [referência não resolvida]
- src/archivia/performance_profiler.py [src/archivia/performance_profiler.py:L1-L69] --imports (extracted)--> pathlib [referência não resolvida]
- src/archivia/performance_profiler.py [src/archivia/performance_profiler.py:L1-L69] --imports (extracted)--> pstats [referência não resolvida]
- src/archivia/performance_profiler.py [src/archivia/performance_profiler.py:L1-L69] --imports (extracted)--> time [referência não resolvida]
- src/archivia/performance_profiler.py#PerformanceProfiler [src/archivia/performance_profiler.py:L12-L61] --contains (extracted)--> src/archivia/performance_profiler.py#PerformanceProfiler.__init__ [src/archivia/performance_profiler.py:L14-L16]
- src/archivia/performance_profiler.py#PerformanceProfiler [src/archivia/performance_profiler.py:L12-L61] --contains (extracted)--> src/archivia/performance_profiler.py#PerformanceProfiler.run [src/archivia/performance_profiler.py:L28-L61]
- src/archivia/performance_profiler.py#PerformanceProfiler [src/archivia/performance_profiler.py:L12-L61] --contains (extracted)--> src/archivia/performance_profiler.py#PerformanceProfiler.stage [src/archivia/performance_profiler.py:L19-L26]

## Relações de entrada

- scripts/profile_native_restoration.py#main [scripts/profile_native_restoration.py:L12-L74] --calls (inferred)--> src/archivia/performance_profiler.py#PerformanceProfiler [src/archivia/performance_profiler.py:L12-L61]
- scripts/profile_native_restoration.py#main [scripts/profile_native_restoration.py:L12-L74] --calls (inferred)--> src/archivia/performance_profiler.py#PerformanceProfiler.run [src/archivia/performance_profiler.py:L28-L61]
- scripts/profile_native_restoration.py#main [scripts/profile_native_restoration.py:L12-L74] --calls (inferred)--> src/archivia/performance_profiler.py#write_profile_json [src/archivia/performance_profiler.py:L64-L68]
- scripts/profile_native_restoration.py#main.operation [scripts/profile_native_restoration.py:L54-L56] --calls (inferred)--> src/archivia/performance_profiler.py#PerformanceProfiler.stage [src/archivia/performance_profiler.py:L19-L26]
- src/archivia/performance_profiler.py [src/archivia/performance_profiler.py:L1-L69] --contains (extracted)--> src/archivia/performance_profiler.py#PerformanceProfiler [src/archivia/performance_profiler.py:L12-L61]
- src/archivia/performance_profiler.py [src/archivia/performance_profiler.py:L1-L69] --contains (extracted)--> src/archivia/performance_profiler.py#write_profile_json [src/archivia/performance_profiler.py:L64-L68]
- src/archivia/performance_profiler.py#PerformanceProfiler [src/archivia/performance_profiler.py:L12-L61] --contains (extracted)--> src/archivia/performance_profiler.py#PerformanceProfiler.__init__ [src/archivia/performance_profiler.py:L14-L16]
- src/archivia/performance_profiler.py#PerformanceProfiler [src/archivia/performance_profiler.py:L12-L61] --contains (extracted)--> src/archivia/performance_profiler.py#PerformanceProfiler.run [src/archivia/performance_profiler.py:L28-L61]
- src/archivia/performance_profiler.py#PerformanceProfiler [src/archivia/performance_profiler.py:L12-L61] --contains (extracted)--> src/archivia/performance_profiler.py#PerformanceProfiler.stage [src/archivia/performance_profiler.py:L19-L26]
