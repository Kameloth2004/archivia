# tests/test_sha256_paged_fixture.py

## Símbolos

- tests/test_sha256_paged_fixture.py [tests/test_sha256_paged_fixture.py:L1-L84]
- tests/test_sha256_paged_fixture.py#PagedFixtureTests [tests/test_sha256_paged_fixture.py:L14-L79]
- tests/test_sha256_paged_fixture.py#PagedFixtureTests.test_generator_produces_expected_groups_between_pages_without_changes [tests/test_sha256_paged_fixture.py:L15-L49]
- tests/test_sha256_paged_fixture.py#PagedFixtureTests.test_generator_rejects_existing_content_and_paths_outside_tests [tests/test_sha256_paged_fixture.py:L68-L79]
- tests/test_sha256_paged_fixture.py#PagedFixtureTests.test_sample_of_100_is_partial_and_cross_page_pairs_can_be_missed [tests/test_sha256_paged_fixture.py:L51-L66]

## Relações de saída

- tests/test_sha256_paged_fixture.py [tests/test_sha256_paged_fixture.py:L1-L84] --contains (extracted)--> tests/test_sha256_paged_fixture.py#PagedFixtureTests [tests/test_sha256_paged_fixture.py:L14-L79]
- tests/test_sha256_paged_fixture.py [tests/test_sha256_paged_fixture.py:L1-L84] --imports (extracted)--> archivia.catalog [referência não resolvida]
- tests/test_sha256_paged_fixture.py [tests/test_sha256_paged_fixture.py:L1-L84] --imports (extracted)--> archivia.duplicates [referência não resolvida]
- tests/test_sha256_paged_fixture.py [tests/test_sha256_paged_fixture.py:L1-L84] --imports (extracted)--> archivia.inventory [referência não resolvida]
- tests/test_sha256_paged_fixture.py [tests/test_sha256_paged_fixture.py:L1-L84] --imports (extracted)--> generate_sha256_paged_demo [referência não resolvida]
- tests/test_sha256_paged_fixture.py [tests/test_sha256_paged_fixture.py:L1-L84] --imports (extracted)--> pathlib [referência não resolvida]
- tests/test_sha256_paged_fixture.py [tests/test_sha256_paged_fixture.py:L1-L84] --imports (extracted)--> support [referência não resolvida]
- tests/test_sha256_paged_fixture.py [tests/test_sha256_paged_fixture.py:L1-L84] --imports (extracted)--> unittest [referência não resolvida]
- tests/test_sha256_paged_fixture.py#PagedFixtureTests [tests/test_sha256_paged_fixture.py:L14-L79] --contains (extracted)--> tests/test_sha256_paged_fixture.py#PagedFixtureTests.test_generator_produces_expected_groups_between_pages_without_changes [tests/test_sha256_paged_fixture.py:L15-L49]
- tests/test_sha256_paged_fixture.py#PagedFixtureTests [tests/test_sha256_paged_fixture.py:L14-L79] --contains (extracted)--> tests/test_sha256_paged_fixture.py#PagedFixtureTests.test_generator_rejects_existing_content_and_paths_outside_tests [tests/test_sha256_paged_fixture.py:L68-L79]
- tests/test_sha256_paged_fixture.py#PagedFixtureTests [tests/test_sha256_paged_fixture.py:L14-L79] --contains (extracted)--> tests/test_sha256_paged_fixture.py#PagedFixtureTests.test_sample_of_100_is_partial_and_cross_page_pairs_can_be_missed [tests/test_sha256_paged_fixture.py:L51-L66]
- tests/test_sha256_paged_fixture.py#PagedFixtureTests.test_generator_produces_expected_groups_between_pages_without_changes [tests/test_sha256_paged_fixture.py:L15-L49] --calls (inferred)--> src/archivia/catalog.py#store_inventory [src/archivia/catalog.py:L41-L85]
- tests/test_sha256_paged_fixture.py#PagedFixtureTests.test_generator_produces_expected_groups_between_pages_without_changes [tests/test_sha256_paged_fixture.py:L15-L49] --calls (inferred)--> src/archivia/duplicates.py#verify_duplicate_hashes [src/archivia/duplicates.py:L79-L219]
- tests/test_sha256_paged_fixture.py#PagedFixtureTests.test_generator_produces_expected_groups_between_pages_without_changes [tests/test_sha256_paged_fixture.py:L15-L49] --calls (inferred)--> src/archivia/inventory.py#inventory [src/archivia/inventory.py:L42-L115]
- tests/test_sha256_paged_fixture.py#PagedFixtureTests.test_generator_produces_expected_groups_between_pages_without_changes [tests/test_sha256_paged_fixture.py:L15-L49] --calls (inferred)--> tests/generate_sha256_paged_demo.py#generate_fixture [tests/generate_sha256_paged_demo.py:L42-L66]
- tests/test_sha256_paged_fixture.py#PagedFixtureTests.test_generator_produces_expected_groups_between_pages_without_changes [tests/test_sha256_paged_fixture.py:L15-L49] --calls (inferred)--> tests/support.py#temporary_test_directory [tests/support.py:L17-L21]
- tests/test_sha256_paged_fixture.py#PagedFixtureTests.test_generator_rejects_existing_content_and_paths_outside_tests [tests/test_sha256_paged_fixture.py:L68-L79] --calls (inferred)--> tests/generate_sha256_paged_demo.py#fixture_payloads [tests/generate_sha256_paged_demo.py:L18-L39]
- tests/test_sha256_paged_fixture.py#PagedFixtureTests.test_generator_rejects_existing_content_and_paths_outside_tests [tests/test_sha256_paged_fixture.py:L68-L79] --calls (inferred)--> tests/generate_sha256_paged_demo.py#generate_fixture [tests/generate_sha256_paged_demo.py:L42-L66]
- tests/test_sha256_paged_fixture.py#PagedFixtureTests.test_generator_rejects_existing_content_and_paths_outside_tests [tests/test_sha256_paged_fixture.py:L68-L79] --calls (inferred)--> tests/support.py#temporary_test_directory [tests/support.py:L17-L21]
- tests/test_sha256_paged_fixture.py#PagedFixtureTests.test_sample_of_100_is_partial_and_cross_page_pairs_can_be_missed [tests/test_sha256_paged_fixture.py:L51-L66] --calls (inferred)--> src/archivia/catalog.py#store_inventory [src/archivia/catalog.py:L41-L85]
- tests/test_sha256_paged_fixture.py#PagedFixtureTests.test_sample_of_100_is_partial_and_cross_page_pairs_can_be_missed [tests/test_sha256_paged_fixture.py:L51-L66] --calls (inferred)--> src/archivia/duplicates.py#verify_duplicate_hashes [src/archivia/duplicates.py:L79-L219]
- tests/test_sha256_paged_fixture.py#PagedFixtureTests.test_sample_of_100_is_partial_and_cross_page_pairs_can_be_missed [tests/test_sha256_paged_fixture.py:L51-L66] --calls (inferred)--> src/archivia/inventory.py#inventory [src/archivia/inventory.py:L42-L115]
- tests/test_sha256_paged_fixture.py#PagedFixtureTests.test_sample_of_100_is_partial_and_cross_page_pairs_can_be_missed [tests/test_sha256_paged_fixture.py:L51-L66] --calls (inferred)--> tests/generate_sha256_paged_demo.py#generate_fixture [tests/generate_sha256_paged_demo.py:L42-L66]
- tests/test_sha256_paged_fixture.py#PagedFixtureTests.test_sample_of_100_is_partial_and_cross_page_pairs_can_be_missed [tests/test_sha256_paged_fixture.py:L51-L66] --calls (inferred)--> tests/support.py#temporary_test_directory [tests/support.py:L17-L21]

## Relações de entrada

- tests/test_sha256_paged_fixture.py [tests/test_sha256_paged_fixture.py:L1-L84] --contains (extracted)--> tests/test_sha256_paged_fixture.py#PagedFixtureTests [tests/test_sha256_paged_fixture.py:L14-L79]
- tests/test_sha256_paged_fixture.py#PagedFixtureTests [tests/test_sha256_paged_fixture.py:L14-L79] --contains (extracted)--> tests/test_sha256_paged_fixture.py#PagedFixtureTests.test_generator_produces_expected_groups_between_pages_without_changes [tests/test_sha256_paged_fixture.py:L15-L49]
- tests/test_sha256_paged_fixture.py#PagedFixtureTests [tests/test_sha256_paged_fixture.py:L14-L79] --contains (extracted)--> tests/test_sha256_paged_fixture.py#PagedFixtureTests.test_generator_rejects_existing_content_and_paths_outside_tests [tests/test_sha256_paged_fixture.py:L68-L79]
- tests/test_sha256_paged_fixture.py#PagedFixtureTests [tests/test_sha256_paged_fixture.py:L14-L79] --contains (extracted)--> tests/test_sha256_paged_fixture.py#PagedFixtureTests.test_sample_of_100_is_partial_and_cross_page_pairs_can_be_missed [tests/test_sha256_paged_fixture.py:L51-L66]
