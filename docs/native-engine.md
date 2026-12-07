# ArchivIA Native Engine — experimental
The native extension is optional and is not yet connected to production restoration.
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
