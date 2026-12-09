# tests/test_native_profiles.py

## Símbolos

- tests/test_native_profiles.py [tests/test_native_profiles.py:L1-L84]
- tests/test_native_profiles.py#NativeProfilesTests [tests/test_native_profiles.py:L10-L83]
- tests/test_native_profiles.py#NativeProfilesTests.fixture [tests/test_native_profiles.py:L11-L18]
- tests/test_native_profiles.py#NativeProfilesTests.test_accumulation_strategies [tests/test_native_profiles.py:L65-L83]
- tests/test_native_profiles.py#NativeProfilesTests.test_fallback_and_validation [tests/test_native_profiles.py:L20-L32]
- tests/test_native_profiles.py#NativeProfilesTests.test_insufficient_context_and_constant [tests/test_native_profiles.py:L56-L63]
- tests/test_native_profiles.py#NativeProfilesTests.test_native_profiles_close [tests/test_native_profiles.py:L34-L54]

## Relações de saída

- tests/test_native_profiles.py [tests/test_native_profiles.py:L1-L84] --contains (extracted)--> tests/test_native_profiles.py#NativeProfilesTests [tests/test_native_profiles.py:L10-L83]
- tests/test_native_profiles.py [tests/test_native_profiles.py:L1-L84] --imports (extracted)--> archivia [referência não resolvida]
- tests/test_native_profiles.py [tests/test_native_profiles.py:L1-L84] --imports (extracted)--> unittest [referência não resolvida]
- tests/test_native_profiles.py [tests/test_native_profiles.py:L1-L84] --imports (extracted)--> unittest.mock [referência não resolvida]
- tests/test_native_profiles.py#NativeProfilesTests [tests/test_native_profiles.py:L10-L83] --contains (extracted)--> tests/test_native_profiles.py#NativeProfilesTests.fixture [tests/test_native_profiles.py:L11-L18]
- tests/test_native_profiles.py#NativeProfilesTests [tests/test_native_profiles.py:L10-L83] --contains (extracted)--> tests/test_native_profiles.py#NativeProfilesTests.test_accumulation_strategies [tests/test_native_profiles.py:L65-L83]
- tests/test_native_profiles.py#NativeProfilesTests [tests/test_native_profiles.py:L10-L83] --contains (extracted)--> tests/test_native_profiles.py#NativeProfilesTests.test_fallback_and_validation [tests/test_native_profiles.py:L20-L32]
- tests/test_native_profiles.py#NativeProfilesTests [tests/test_native_profiles.py:L10-L83] --contains (extracted)--> tests/test_native_profiles.py#NativeProfilesTests.test_insufficient_context_and_constant [tests/test_native_profiles.py:L56-L63]
- tests/test_native_profiles.py#NativeProfilesTests [tests/test_native_profiles.py:L10-L83] --contains (extracted)--> tests/test_native_profiles.py#NativeProfilesTests.test_native_profiles_close [tests/test_native_profiles.py:L34-L54]
- tests/test_native_profiles.py#NativeProfilesTests.test_fallback_and_validation [tests/test_native_profiles.py:L20-L32] --calls (extracted)--> tests/test_native_profiles.py#NativeProfilesTests.fixture [tests/test_native_profiles.py:L11-L18]
- tests/test_native_profiles.py#NativeProfilesTests.test_native_profiles_close [tests/test_native_profiles.py:L34-L54] --calls (extracted)--> tests/test_native_profiles.py#NativeProfilesTests.fixture [tests/test_native_profiles.py:L11-L18]

## Relações de entrada

- tests/test_native_profiles.py [tests/test_native_profiles.py:L1-L84] --contains (extracted)--> tests/test_native_profiles.py#NativeProfilesTests [tests/test_native_profiles.py:L10-L83]
- tests/test_native_profiles.py#NativeProfilesTests [tests/test_native_profiles.py:L10-L83] --contains (extracted)--> tests/test_native_profiles.py#NativeProfilesTests.fixture [tests/test_native_profiles.py:L11-L18]
- tests/test_native_profiles.py#NativeProfilesTests [tests/test_native_profiles.py:L10-L83] --contains (extracted)--> tests/test_native_profiles.py#NativeProfilesTests.test_accumulation_strategies [tests/test_native_profiles.py:L65-L83]
- tests/test_native_profiles.py#NativeProfilesTests [tests/test_native_profiles.py:L10-L83] --contains (extracted)--> tests/test_native_profiles.py#NativeProfilesTests.test_fallback_and_validation [tests/test_native_profiles.py:L20-L32]
- tests/test_native_profiles.py#NativeProfilesTests [tests/test_native_profiles.py:L10-L83] --contains (extracted)--> tests/test_native_profiles.py#NativeProfilesTests.test_insufficient_context_and_constant [tests/test_native_profiles.py:L56-L63]
- tests/test_native_profiles.py#NativeProfilesTests [tests/test_native_profiles.py:L10-L83] --contains (extracted)--> tests/test_native_profiles.py#NativeProfilesTests.test_native_profiles_close [tests/test_native_profiles.py:L34-L54]
- tests/test_native_profiles.py#NativeProfilesTests.test_fallback_and_validation [tests/test_native_profiles.py:L20-L32] --calls (extracted)--> tests/test_native_profiles.py#NativeProfilesTests.fixture [tests/test_native_profiles.py:L11-L18]
- tests/test_native_profiles.py#NativeProfilesTests.test_native_profiles_close [tests/test_native_profiles.py:L34-L54] --calls (extracted)--> tests/test_native_profiles.py#NativeProfilesTests.fixture [tests/test_native_profiles.py:L11-L18]
