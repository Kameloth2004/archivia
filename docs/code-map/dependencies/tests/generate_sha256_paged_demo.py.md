# tests/generate_sha256_paged_demo.py

## Símbolos

- tests/generate_sha256_paged_demo.py [tests/generate_sha256_paged_demo.py:L1-L88]
- tests/generate_sha256_paged_demo.py#fixture_payloads [tests/generate_sha256_paged_demo.py:L18-L39]
- tests/generate_sha256_paged_demo.py#generate_fixture [tests/generate_sha256_paged_demo.py:L42-L66]
- tests/generate_sha256_paged_demo.py#main [tests/generate_sha256_paged_demo.py:L69-L83]

## Relações de saída

- tests/generate_sha256_paged_demo.py [tests/generate_sha256_paged_demo.py:L1-L88] --calls (extracted)--> tests/generate_sha256_paged_demo.py#main [tests/generate_sha256_paged_demo.py:L69-L83]
- tests/generate_sha256_paged_demo.py [tests/generate_sha256_paged_demo.py:L1-L88] --contains (extracted)--> tests/generate_sha256_paged_demo.py#fixture_payloads [tests/generate_sha256_paged_demo.py:L18-L39]
- tests/generate_sha256_paged_demo.py [tests/generate_sha256_paged_demo.py:L1-L88] --contains (extracted)--> tests/generate_sha256_paged_demo.py#generate_fixture [tests/generate_sha256_paged_demo.py:L42-L66]
- tests/generate_sha256_paged_demo.py [tests/generate_sha256_paged_demo.py:L1-L88] --contains (extracted)--> tests/generate_sha256_paged_demo.py#main [tests/generate_sha256_paged_demo.py:L69-L83]
- tests/generate_sha256_paged_demo.py [tests/generate_sha256_paged_demo.py:L1-L88] --imports (extracted)--> argparse [referência não resolvida]
- tests/generate_sha256_paged_demo.py [tests/generate_sha256_paged_demo.py:L1-L88] --imports (extracted)--> pathlib [referência não resolvida]
- tests/generate_sha256_paged_demo.py#generate_fixture [tests/generate_sha256_paged_demo.py:L42-L66] --calls (extracted)--> tests/generate_sha256_paged_demo.py#fixture_payloads [tests/generate_sha256_paged_demo.py:L18-L39]
- tests/generate_sha256_paged_demo.py#main [tests/generate_sha256_paged_demo.py:L69-L83] --calls (extracted)--> tests/generate_sha256_paged_demo.py#generate_fixture [tests/generate_sha256_paged_demo.py:L42-L66]

## Relações de entrada

- tests/generate_sha256_paged_demo.py [tests/generate_sha256_paged_demo.py:L1-L88] --calls (extracted)--> tests/generate_sha256_paged_demo.py#main [tests/generate_sha256_paged_demo.py:L69-L83]
- tests/generate_sha256_paged_demo.py [tests/generate_sha256_paged_demo.py:L1-L88] --contains (extracted)--> tests/generate_sha256_paged_demo.py#fixture_payloads [tests/generate_sha256_paged_demo.py:L18-L39]
- tests/generate_sha256_paged_demo.py [tests/generate_sha256_paged_demo.py:L1-L88] --contains (extracted)--> tests/generate_sha256_paged_demo.py#generate_fixture [tests/generate_sha256_paged_demo.py:L42-L66]
- tests/generate_sha256_paged_demo.py [tests/generate_sha256_paged_demo.py:L1-L88] --contains (extracted)--> tests/generate_sha256_paged_demo.py#main [tests/generate_sha256_paged_demo.py:L69-L83]
- tests/generate_sha256_paged_demo.py#generate_fixture [tests/generate_sha256_paged_demo.py:L42-L66] --calls (extracted)--> tests/generate_sha256_paged_demo.py#fixture_payloads [tests/generate_sha256_paged_demo.py:L18-L39]
- tests/generate_sha256_paged_demo.py#main [tests/generate_sha256_paged_demo.py:L69-L83] --calls (extracted)--> tests/generate_sha256_paged_demo.py#generate_fixture [tests/generate_sha256_paged_demo.py:L42-L66]
- tests/test_duplicate_sessions.py#ProgressiveDuplicateSessionTests._make [tests/test_duplicate_sessions.py:L15-L23] --calls (inferred)--> tests/generate_sha256_paged_demo.py#generate_fixture [tests/generate_sha256_paged_demo.py:L42-L66]
- tests/test_sha256_paged_fixture.py#PagedFixtureTests.test_generator_produces_expected_groups_between_pages_without_changes [tests/test_sha256_paged_fixture.py:L15-L49] --calls (inferred)--> tests/generate_sha256_paged_demo.py#generate_fixture [tests/generate_sha256_paged_demo.py:L42-L66]
- tests/test_sha256_paged_fixture.py#PagedFixtureTests.test_generator_rejects_existing_content_and_paths_outside_tests [tests/test_sha256_paged_fixture.py:L68-L79] --calls (inferred)--> tests/generate_sha256_paged_demo.py#fixture_payloads [tests/generate_sha256_paged_demo.py:L18-L39]
- tests/test_sha256_paged_fixture.py#PagedFixtureTests.test_generator_rejects_existing_content_and_paths_outside_tests [tests/test_sha256_paged_fixture.py:L68-L79] --calls (inferred)--> tests/generate_sha256_paged_demo.py#generate_fixture [tests/generate_sha256_paged_demo.py:L42-L66]
- tests/test_sha256_paged_fixture.py#PagedFixtureTests.test_sample_of_100_is_partial_and_cross_page_pairs_can_be_missed [tests/test_sha256_paged_fixture.py:L51-L66] --calls (inferred)--> tests/generate_sha256_paged_demo.py#generate_fixture [tests/generate_sha256_paged_demo.py:L42-L66]
