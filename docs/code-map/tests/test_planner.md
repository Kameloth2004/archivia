# tests/test_planner.py

- PlannerTests · class · L12-L349 — class PlannerTests(unittest.TestCase)
- test_proposes_without_moving_or_modifying · method · L13-L30 — def test_proposes_without_moving_or_modifying(self)
- test_blocks_existing_destination · method · L32-L46 — def test_blocks_existing_destination(self)
- test_blocks_duplicate_target_names_from_different_folders · method · L48-L64 — def test_blocks_duplicate_target_names_from_different_folders(self): # TEST-ONLY: nomes iguais em pastas distintas não devem competir pelo destino.
- test_blocks_changed_file · method · L66-L79 — def test_blocks_changed_file(self)
- test_invalid_limit_or_destination · method · L81-L91 — def test_invalid_limit_or_destination(self)
- test_flat_consolidation_is_paginated_without_loading_full_catalog · method · L93-L123 — def test_flat_consolidation_is_paginated_without_loading_full_catalog(self): # TEST-ONLY: exemplo Adele, centenas de imagens em subpastas sintéticas.
- test_flat_plan_can_select_older_snapshot_without_changing_sources · method · L125-L146 — def test_flat_plan_can_select_older_snapshot_without_changing_sources(self)
- test_full_consolidation_detects_cross_page_collisions_without_writing · method · L148-L175 — def test_full_consolidation_detects_cross_page_collisions_without_writing(self): # TEST-ONLY: nome idêntico nos extremos de páginas SQL diferentes.
- test_full_consolidation_cap_reports_pending_and_keeps_other_snapshot_out · method · L177-L205 — def test_full_consolidation_cap_reports_pending_and_keeps_other_snapshot_out(self)
- test_full_consolidation_blocks_existing_casefold_and_changed_sources · method · L207-L227 — def test_full_consolidation_blocks_existing_casefold_and_changed_sources(self)
- test_date_plan_proposes_year_month_without_writing · method · L229-L251 — def test_date_plan_proposes_year_month_without_writing(self): # TEST-ONLY: destino AAAA/MM fictício, nunca criado.
- test_date_plan_collision_and_changed_files_are_blocked · method · L253-L275 — def test_date_plan_collision_and_changed_files_are_blocked(self): # TEST-ONLY: dois arquivos idênticos no nome, mesmo destino anual.
- test_date_plan_flags_metadata_duplicates_without_hashing_or_writing · method · L277-L300 — def test_date_plan_flags_metadata_duplicates_without_hashing_or_writing(self): # TEST-ONLY: mesmo nome e tamanho são apenas suspeita, não duplicidade comprovada.
- test_date_plan_suggests_name_when_target_exists_without_overwriting · method · L302-L323 — def test_date_plan_suggests_name_when_target_exists_without_overwriting(self): # TEST-ONLY: destino existente bloqueia proposta, alternativa é apenas texto.
- test_date_plan_rejects_missing_destination_and_invalid_limits · method · L325-L337 — def test_date_plan_rejects_missing_destination_and_invalid_limits(self)
- test_plan_never_creates_destination · method · L339-L349 — def test_plan_never_creates_destination(self)
