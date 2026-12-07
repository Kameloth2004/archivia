# ArchivIA Native Engine — experimental
The native extension is optional. On this experimental branch, regional residual and periodic profile correction use the native wave kernel automatically when available; other restoration stages remain in Python/NumPy.
The bridge compares the existing regional wave interpolation kernel with a C++17 implementation.
No GPU or external image libraries are required.

## Windows
Use the existing Python virtual environment, 64-bit Python, CMake and Microsoft Visual Studio Build Tools with Desktop development with C++ and Windows SDK.
From Git Bash at the repository root:
```bash
python -m pip install "pybind11>=2.13,<4" "cmake>=3.18,<5"
cmake -S native -B native/build -A x64 -DPython_EXECUTABLE="$(python -c 'import sys; print(sys.executable)')" -Dpybind11_DIR="$(python -m pybind11 --cmakedir)"
cmake --build native/build --config Release
cmake --install native/build --config Release --prefix "$(pwd -W)/src"
python -m unittest discover -s tests -p "test_native_bridge.py" -v
python scripts/benchmark_native_wave.py
```
Use the Visual Studio generator; if another generator is configured use a fresh build directory.
The editable installation must resolve archivia to src/archivia.
Do not commit generated binaries. Remove the compiled extension before switching to branches without the native engine.
Native parity tests are skipped if the extension is absent; skipped tests do not validate compilation.
Benchmark is a single kernel, not end-to-end restoration. C++ releases the GIL but is currently single-threaded.
No fast-math or mandatory CPU instruction-set tuning is used.
The static Graft map may not resolve dynamic extension bindings; record bindings explicitly here.
Python native_bridge.wave -> _archivia_native.wave -> native/bindings.cpp.

## Integrated restoration validation
Both preview functions accept backend="auto", "numpy" or "native". The resolved backend is recorded in their reports; the residual refinement inherits the same backend. Forced native mode fails explicitly if the module is missing; automatic mode falls back only when the module is unavailable, not on computational exceptions.

```bash
python -m unittest discover -s tests -p "test_native*.py" -v
python -m unittest discover -s tests -v
python scripts/benchmark_native_restoration.py
python scripts/benchmark_native_restoration.py --image "D:/path/photo.png" --period 23.45
```
The full-filter benchmark checks exact output pixels and report parity (excluding backend metadata) before timing. No-op/rejected previews are not timed. It includes diagnosis, correction and remeasurement, but excludes GUI and file decoding. Peak memory is not measured. The UI has no backend selector yet. The compiled binary has not changed since the isolated wave benchmark; no rebuild is needed for this Python-only integration.

## Recorded initial local benchmark (2026-12-07)
Windows x64, CPython 3.12.0, MSVC 19.29, pybind11 3.1.0, Release. User-reported median results:

| Tile | NumPy ms | Native ms | Speedup | Max absolute error |
|---|---:|---:|---:|---:|
| 128x512 | 2.297 | 0.345 | 6.65 | 4.44e-16 |
| 128x2048 | 8.363 | 1.688 | 4.95 | 4.44e-16 |
| 512x2048 | 33.756 | 6.681 | 5.05 | 2.22e-16 |

All three bridge tests passed locally before integration. Full-filter validation remains pending.
