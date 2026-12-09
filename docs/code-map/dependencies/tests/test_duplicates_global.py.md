# tests/test_duplicates_global.py

## Símbolos

- tests/test_duplicates_global.py [tests/test_duplicates_global.py:L1-L111]
- tests/test_duplicates_global.py#GlobalCandidatesTests [tests/test_duplicates_global.py:L16-L106]
- tests/test_duplicates_global.py#GlobalCandidatesTests.test_global_detects_distant_pair_in_snapshot_above_one_thousand [tests/test_duplicates_global.py:L63-L81]
- tests/test_duplicates_global.py#GlobalCandidatesTests.test_global_rejects_invalid_args_and_preserves_originals [tests/test_duplicates_global.py:L83-L106]
- tests/test_duplicates_global.py#GlobalCandidatesTests.test_global_scope_uses_all_eight_fixture_files [tests/test_duplicates_global.py:L17-L36]
- tests/test_duplicates_global.py#GlobalCandidatesTests.test_group_not_sliced_even_when_larger_than_candidate_limit [tests/test_duplicates_global.py:L38-L61]

## Relações de saída

- tests/test_duplicates_global.py [tests/test_duplicates_global.py:L1-L111] --contains (extracted)--> tests/test_duplicates_global.py#GlobalCandidatesTests [tests/test_duplicates_global.py:L16-L106]
- tests/test_duplicates_global.py [tests/test_duplicates_global.py:L1-L111] --imports (extracted)--> archivia.catalog [referência não resolvida]
- tests/test_duplicates_global.py [tests/test_duplicates_global.py:L1-L111] --imports (extracted)--> archivia.duplicates [referência não resolvida]
- tests/test_duplicates_global.py [tests/test_duplicates_global.py:L1-L111] --imports (extracted)--> archivia.inventory [referência não resolvida]
- tests/test_duplicates_global.py [tests/test_duplicates_global.py:L1-L111] --imports (extracted)--> pathlib [referência não resolvida]
- tests/test_duplicates_global.py [tests/test_duplicates_global.py:L1-L111] --imports (extracted)--> shutil [referência não resolvida]
- tests/test_duplicates_global.py [tests/test_duplicates_global.py:L1-L111] --imports (extracted)--> support [referência não resolvida]
- tests/test_duplicates_global.py [tests/test_duplicates_global.py:L1-L111] --imports (extracted)--> unittest [referência não resolvida]
- tests/test_duplicates_global.py#GlobalCandidatesTests [tests/test_duplicates_global.py:L16-L106] --contains (extracted)--> tests/test_duplicates_global.py#GlobalCandidatesTests.test_global_detects_distant_pair_in_snapshot_above_one_thousand [tests/test_duplicates_global.py:L63-L81]
- tests/test_duplicates_global.py#GlobalCandidatesTests [tests/test_duplicates_global.py:L16-L106] --contains (extracted)--> tests/test_duplicates_global.py#GlobalCandidatesTests.test_global_rejects_invalid_args_and_preserves_originals [tests/test_duplicates_global.py:L83-L106]
- tests/test_duplicates_global.py#GlobalCandidatesTests [tests/test_duplicates_global.py:L16-L106] --contains (extracted)--> tests/test_duplicates_global.py#GlobalCandidatesTests.test_global_scope_uses_all_eight_fixture_files [tests/test_duplicates_global.py:L17-L36]
- tests/test_duplicates_global.py#GlobalCandidatesTests [tests/test_duplicates_global.py:L16-L106] --contains (extracted)--> tests/test_duplicates_global.py#GlobalCandidatesTests.test_group_not_sliced_even_when_larger_than_candidate_limit [tests/test_duplicates_global.py:L38-L61]
- tests/test_duplicates_global.py#GlobalCandidatesTests.test_global_detects_distant_pair_in_snapshot_above_one_thousand [tests/test_duplicates_global.py:L63-L81] --calls (inferred)--> src/archivia/catalog.py#store_inventory [src/archivia/catalog.py:L41-L85]
- tests/test_duplicates_global.py#GlobalCandidatesTests.test_global_detects_distant_pair_in_snapshot_above_one_thousand [tests/test_duplicates_global.py:L63-L81] --calls (inferred)--> src/archivia/duplicates.py#verify_snapshot_duplicate_candidates [src/archivia/duplicates.py:L226-L406]
- tests/test_duplicates_global.py#GlobalCandidatesTests.test_global_detects_distant_pair_in_snapshot_above_one_thousand [tests/test_duplicates_global.py:L63-L81] --calls (inferred)--> src/archivia/inventory.py#inventory [src/archivia/inventory.py:L42-L115]
- tests/test_duplicates_global.py#GlobalCandidatesTests.test_global_detects_distant_pair_in_snapshot_above_one_thousand [tests/test_duplicates_global.py:L63-L81] --calls (inferred)--> tests/support.py#temporary_test_directory [tests/support.py:L17-L21]
- tests/test_duplicates_global.py#GlobalCandidatesTests.test_global_rejects_invalid_args_and_preserves_originals [tests/test_duplicates_global.py:L83-L106] --calls (inferred)--> src/archivia/catalog.py#store_inventory [src/archivia/catalog.py:L41-L85]
- tests/test_duplicates_global.py#GlobalCandidatesTests.test_global_rejects_invalid_args_and_preserves_originals [tests/test_duplicates_global.py:L83-L106] --calls (inferred)--> src/archivia/duplicates.py#verify_snapshot_duplicate_candidates [src/archivia/duplicates.py:L226-L406]
- tests/test_duplicates_global.py#GlobalCandidatesTests.test_global_rejects_invalid_args_and_preserves_originals [tests/test_duplicates_global.py:L83-L106] --calls (inferred)--> src/archivia/inventory.py#inventory [src/archivia/inventory.py:L42-L115]
- tests/test_duplicates_global.py#GlobalCandidatesTests.test_global_rejects_invalid_args_and_preserves_originals [tests/test_duplicates_global.py:L83-L106] --calls (inferred)--> tests/support.py#temporary_test_directory [tests/support.py:L17-L21]
- tests/test_duplicates_global.py#GlobalCandidatesTests.test_global_scope_uses_all_eight_fixture_files [tests/test_duplicates_global.py:L17-L36] --calls (inferred)--> src/archivia/catalog.py#store_inventory [src/archivia/catalog.py:L41-L85]
- tests/test_duplicates_global.py#GlobalCandidatesTests.test_global_scope_uses_all_eight_fixture_files [tests/test_duplicates_global.py:L17-L36] --calls (inferred)--> src/archivia/duplicates.py#verify_snapshot_duplicate_candidates [src/archivia/duplicates.py:L226-L406]
- tests/test_duplicates_global.py#GlobalCandidatesTests.test_global_scope_uses_all_eight_fixture_files [tests/test_duplicates_global.py:L17-L36] --calls (inferred)--> src/archivia/inventory.py#inventory [src/archivia/inventory.py:L42-L115]
- tests/test_duplicates_global.py#GlobalCandidatesTests.test_global_scope_uses_all_eight_fixture_files [tests/test_duplicates_global.py:L17-L36] --calls (inferred)--> tests/support.py#temporary_test_directory [tests/support.py:L17-L21]
- tests/test_duplicates_global.py#GlobalCandidatesTests.test_group_not_sliced_even_when_larger_than_candidate_limit [tests/test_duplicates_global.py:L38-L61] --calls (inferred)--> src/archivia/catalog.py#store_inventory [src/archivia/catalog.py:L41-L85]
- tests/test_duplicates_global.py#GlobalCandidatesTests.test_group_not_sliced_even_when_larger_than_candidate_limit [tests/test_duplicates_global.py:L38-L61] --calls (inferred)--> src/archivia/duplicates.py#verify_snapshot_duplicate_candidates [src/archivia/duplicates.py:L226-L406]
- tests/test_duplicates_global.py#GlobalCandidatesTests.test_group_not_sliced_even_when_larger_than_candidate_limit [tests/test_duplicates_global.py:L38-L61] --calls (inferred)--> src/archivia/inventory.py#inventory [src/archivia/inventory.py:L42-L115]
- tests/test_duplicates_global.py#GlobalCandidatesTests.test_group_not_sliced_even_when_larger_than_candidate_limit [tests/test_duplicates_global.py:L38-L61] --calls (inferred)--> tests/support.py#temporary_test_directory [tests/support.py:L17-L21]

## Relações de entrada

- tests/test_duplicates_global.py [tests/test_duplicates_global.py:L1-L111] --contains (extracted)--> tests/test_duplicates_global.py#GlobalCandidatesTests [tests/test_duplicates_global.py:L16-L106]
- tests/test_duplicates_global.py#GlobalCandidatesTests [tests/test_duplicates_global.py:L16-L106] --contains (extracted)--> tests/test_duplicates_global.py#GlobalCandidatesTests.test_global_detects_distant_pair_in_snapshot_above_one_thousand [tests/test_duplicates_global.py:L63-L81]
- tests/test_duplicates_global.py#GlobalCandidatesTests [tests/test_duplicates_global.py:L16-L106] --contains (extracted)--> tests/test_duplicates_global.py#GlobalCandidatesTests.test_global_rejects_invalid_args_and_preserves_originals [tests/test_duplicates_global.py:L83-L106]
- tests/test_duplicates_global.py#GlobalCandidatesTests [tests/test_duplicates_global.py:L16-L106] --contains (extracted)--> tests/test_duplicates_global.py#GlobalCandidatesTests.test_global_scope_uses_all_eight_fixture_files [tests/test_duplicates_global.py:L17-L36]
- tests/test_duplicates_global.py#GlobalCandidatesTests [tests/test_duplicates_global.py:L16-L106] --contains (extracted)--> tests/test_duplicates_global.py#GlobalCandidatesTests.test_group_not_sliced_even_when_larger_than_candidate_limit [tests/test_duplicates_global.py:L38-L61]
