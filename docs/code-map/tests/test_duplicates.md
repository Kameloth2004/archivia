# tests/test_duplicates.py

- DuplicateHashTests · class · L17-L167 — class DuplicateHashTests(unittest.TestCase)
- _catalog_fixture · method · L18-L23 — def _catalog_fixture(self, tmp)
- test_identifies_same_bytes_across_names_and_zero_byte_files · method · L25-L49 — def test_identifies_same_bytes_across_names_and_zero_byte_files(self): # TEST-ONLY: três arquivos iguais, dois vazios e falsos positivos de tamanho/nome.
- test_limits_skip_large_files_and_incomplete_sample · method · L51-L64 — def test_limits_skip_large_files_and_incomplete_sample(self): # TEST-ONLY: amostra de 2 registros, sem afirmar ausência no resto da origem.
- test_rejects_invalid_limits_and_unavailable_catalog · method · L66-L79 — def test_rejects_invalid_limits_and_unavailable_catalog(self)
- test_changed_or_missing_sources_are_not_reported_equal · method · L81-L90 — def test_changed_or_missing_sources_are_not_reported_equal(self)
- test_paged_scan_detects_equal_content_across_pages · method · L92-L119 — def test_paged_scan_detects_equal_content_across_pages(self): # TEST-ONLY: dois conteúdos iguais separados por mais de 100 nomes.
- test_page_limit_prevents_false_global_completeness · method · L121-L140 — def test_page_limit_prevents_false_global_completeness(self): # TEST-ONLY: um par de duplicatas atravessa o limite da amostra.
- test_progress_input_validation_and_budget_maximum · method · L142-L159 — def test_progress_input_validation_and_budget_maximum(self)
- test_total_read_budget_is_respected · method · L161-L167 — def test_total_read_budget_is_respected(self)
