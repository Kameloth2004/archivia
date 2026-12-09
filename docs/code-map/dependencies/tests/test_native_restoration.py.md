# tests/test_native_restoration.py

## Símbolos

- tests/test_native_restoration.py [tests/test_native_restoration.py:L1-L99]
- tests/test_native_restoration.py#NativeRestorationTests [tests/test_native_restoration.py:L13-L98]
- tests/test_native_restoration.py#NativeRestorationTests.cases [tests/test_native_restoration.py:L27-L30]
- tests/test_native_restoration.py#NativeRestorationTests.fixture [tests/test_native_restoration.py:L14-L25]
- tests/test_native_restoration.py#NativeRestorationTests.test_coefficient_fallback_with_older_binary [tests/test_native_restoration.py:L90-L98]
- tests/test_native_restoration.py#NativeRestorationTests.test_coefficient_kernel_dispatch_in_restoration [tests/test_native_restoration.py:L73-L88]
- tests/test_native_restoration.py#NativeRestorationTests.test_fallback_and_forced_unavailable [tests/test_native_restoration.py:L32-L46]
- tests/test_native_restoration.py#NativeRestorationTests.test_native_final_pixels_and_reports [tests/test_native_restoration.py:L48-L70]

## Relações de saída

- tests/test_native_restoration.py [tests/test_native_restoration.py:L1-L99] --contains (extracted)--> tests/test_native_restoration.py#NativeRestorationTests [tests/test_native_restoration.py:L13-L98]
- tests/test_native_restoration.py [tests/test_native_restoration.py:L1-L99] --imports (extracted)--> archivia [referência não resolvida]
- tests/test_native_restoration.py [tests/test_native_restoration.py:L1-L99] --imports (extracted)--> archivia.restoration_band_correct_local [referência não resolvida]
- tests/test_native_restoration.py [tests/test_native_restoration.py:L1-L99] --imports (extracted)--> archivia.restoration_band_correct_profile [referência não resolvida]
- tests/test_native_restoration.py [tests/test_native_restoration.py:L1-L99] --imports (extracted)--> types [referência não resolvida]
- tests/test_native_restoration.py [tests/test_native_restoration.py:L1-L99] --imports (extracted)--> unittest [referência não resolvida]
- tests/test_native_restoration.py [tests/test_native_restoration.py:L1-L99] --imports (extracted)--> unittest.mock [referência não resolvida]
- tests/test_native_restoration.py#NativeRestorationTests [tests/test_native_restoration.py:L13-L98] --contains (extracted)--> tests/test_native_restoration.py#NativeRestorationTests.cases [tests/test_native_restoration.py:L27-L30]
- tests/test_native_restoration.py#NativeRestorationTests [tests/test_native_restoration.py:L13-L98] --contains (extracted)--> tests/test_native_restoration.py#NativeRestorationTests.fixture [tests/test_native_restoration.py:L14-L25]
- tests/test_native_restoration.py#NativeRestorationTests [tests/test_native_restoration.py:L13-L98] --contains (extracted)--> tests/test_native_restoration.py#NativeRestorationTests.test_coefficient_fallback_with_older_binary [tests/test_native_restoration.py:L90-L98]
- tests/test_native_restoration.py#NativeRestorationTests [tests/test_native_restoration.py:L13-L98] --contains (extracted)--> tests/test_native_restoration.py#NativeRestorationTests.test_coefficient_kernel_dispatch_in_restoration [tests/test_native_restoration.py:L73-L88]
- tests/test_native_restoration.py#NativeRestorationTests [tests/test_native_restoration.py:L13-L98] --contains (extracted)--> tests/test_native_restoration.py#NativeRestorationTests.test_fallback_and_forced_unavailable [tests/test_native_restoration.py:L32-L46]
- tests/test_native_restoration.py#NativeRestorationTests [tests/test_native_restoration.py:L13-L98] --contains (extracted)--> tests/test_native_restoration.py#NativeRestorationTests.test_native_final_pixels_and_reports [tests/test_native_restoration.py:L48-L70]
- tests/test_native_restoration.py#NativeRestorationTests.test_coefficient_kernel_dispatch_in_restoration [tests/test_native_restoration.py:L73-L88] --calls (extracted)--> tests/test_native_restoration.py#NativeRestorationTests.cases [tests/test_native_restoration.py:L27-L30]
- tests/test_native_restoration.py#NativeRestorationTests.test_coefficient_kernel_dispatch_in_restoration [tests/test_native_restoration.py:L73-L88] --calls (extracted)--> tests/test_native_restoration.py#NativeRestorationTests.fixture [tests/test_native_restoration.py:L14-L25]
- tests/test_native_restoration.py#NativeRestorationTests.test_fallback_and_forced_unavailable [tests/test_native_restoration.py:L32-L46] --calls (extracted)--> tests/test_native_restoration.py#NativeRestorationTests.cases [tests/test_native_restoration.py:L27-L30]
- tests/test_native_restoration.py#NativeRestorationTests.test_fallback_and_forced_unavailable [tests/test_native_restoration.py:L32-L46] --calls (extracted)--> tests/test_native_restoration.py#NativeRestorationTests.fixture [tests/test_native_restoration.py:L14-L25]
- tests/test_native_restoration.py#NativeRestorationTests.test_native_final_pixels_and_reports [tests/test_native_restoration.py:L48-L70] --calls (extracted)--> tests/test_native_restoration.py#NativeRestorationTests.cases [tests/test_native_restoration.py:L27-L30]
- tests/test_native_restoration.py#NativeRestorationTests.test_native_final_pixels_and_reports [tests/test_native_restoration.py:L48-L70] --calls (extracted)--> tests/test_native_restoration.py#NativeRestorationTests.fixture [tests/test_native_restoration.py:L14-L25]

## Relações de entrada

- tests/test_native_restoration.py [tests/test_native_restoration.py:L1-L99] --contains (extracted)--> tests/test_native_restoration.py#NativeRestorationTests [tests/test_native_restoration.py:L13-L98]
- tests/test_native_restoration.py#NativeRestorationTests [tests/test_native_restoration.py:L13-L98] --contains (extracted)--> tests/test_native_restoration.py#NativeRestorationTests.cases [tests/test_native_restoration.py:L27-L30]
- tests/test_native_restoration.py#NativeRestorationTests [tests/test_native_restoration.py:L13-L98] --contains (extracted)--> tests/test_native_restoration.py#NativeRestorationTests.fixture [tests/test_native_restoration.py:L14-L25]
- tests/test_native_restoration.py#NativeRestorationTests [tests/test_native_restoration.py:L13-L98] --contains (extracted)--> tests/test_native_restoration.py#NativeRestorationTests.test_coefficient_fallback_with_older_binary [tests/test_native_restoration.py:L90-L98]
- tests/test_native_restoration.py#NativeRestorationTests [tests/test_native_restoration.py:L13-L98] --contains (extracted)--> tests/test_native_restoration.py#NativeRestorationTests.test_coefficient_kernel_dispatch_in_restoration [tests/test_native_restoration.py:L73-L88]
- tests/test_native_restoration.py#NativeRestorationTests [tests/test_native_restoration.py:L13-L98] --contains (extracted)--> tests/test_native_restoration.py#NativeRestorationTests.test_fallback_and_forced_unavailable [tests/test_native_restoration.py:L32-L46]
- tests/test_native_restoration.py#NativeRestorationTests [tests/test_native_restoration.py:L13-L98] --contains (extracted)--> tests/test_native_restoration.py#NativeRestorationTests.test_native_final_pixels_and_reports [tests/test_native_restoration.py:L48-L70]
- tests/test_native_restoration.py#NativeRestorationTests.test_coefficient_kernel_dispatch_in_restoration [tests/test_native_restoration.py:L73-L88] --calls (extracted)--> tests/test_native_restoration.py#NativeRestorationTests.cases [tests/test_native_restoration.py:L27-L30]
- tests/test_native_restoration.py#NativeRestorationTests.test_coefficient_kernel_dispatch_in_restoration [tests/test_native_restoration.py:L73-L88] --calls (extracted)--> tests/test_native_restoration.py#NativeRestorationTests.fixture [tests/test_native_restoration.py:L14-L25]
- tests/test_native_restoration.py#NativeRestorationTests.test_fallback_and_forced_unavailable [tests/test_native_restoration.py:L32-L46] --calls (extracted)--> tests/test_native_restoration.py#NativeRestorationTests.cases [tests/test_native_restoration.py:L27-L30]
- tests/test_native_restoration.py#NativeRestorationTests.test_fallback_and_forced_unavailable [tests/test_native_restoration.py:L32-L46] --calls (extracted)--> tests/test_native_restoration.py#NativeRestorationTests.fixture [tests/test_native_restoration.py:L14-L25]
- tests/test_native_restoration.py#NativeRestorationTests.test_native_final_pixels_and_reports [tests/test_native_restoration.py:L48-L70] --calls (extracted)--> tests/test_native_restoration.py#NativeRestorationTests.cases [tests/test_native_restoration.py:L27-L30]
- tests/test_native_restoration.py#NativeRestorationTests.test_native_final_pixels_and_reports [tests/test_native_restoration.py:L48-L70] --calls (extracted)--> tests/test_native_restoration.py#NativeRestorationTests.fixture [tests/test_native_restoration.py:L14-L25]
