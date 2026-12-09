# tests/test_gui_explorer_v2.py

- ExplorerV2Tests · class · L26-L274 — class ExplorerV2Tests(unittest.TestCase)
- setUpClass · method · L28-L29 — def setUpClass(cls)
- setUp · method · L31-L41 — def setUp(self)
- tearDown · method · L43-L55 — def tearDown(self): # clear() descarta tarefas ainda enfileiradas, mas não interrompe # QImageReader já executando em outra thread. No Windows, excluir # a fixture antes do fim da leitura produz WinError 32 intermitente.
- test_directory_guard_denies_outside_and_symlinks · method · L57-L68 — def test_directory_guard_denies_outside_and_symlinks(self)
- test_root_lists_only_direct_children_and_navigation · method · L70-L83 — def test_root_lists_only_direct_children_and_navigation(self)
- test_selection_properties_and_safe_double_click · method · L85-L101 — def test_selection_properties_and_safe_double_click(self)
- test_thumbnail_result_updates_only_current_file_generation · method · L103-L120 — def test_thumbnail_result_updates_only_current_file_generation(self)
- test_real_png_thumbnail_preserves_nanosecond_timestamp_in_signal · method · L122-L149 — def test_real_png_thumbnail_preserves_nanosecond_timestamp_in_signal(self)
- test_viewer_sequence_matches_displayed_file_order_and_skips_folders · method · L151-L172 — def test_viewer_sequence_matches_displayed_file_order_and_skips_folders(self)
- test_viewer_paginates_only_on_demand · method · L174-L184 — def test_viewer_paginates_only_on_demand(self)
- test_navigation_denies_leaving_active_folder · method · L186-L191 — def test_navigation_denies_leaving_active_folder(self)
- test_listing_is_batched_and_refresh_is_readonly · method · L193-L203 — def test_listing_is_batched_and_refresh_is_readonly(self)
- test_loading_more_schedules_layout_and_viewport_repaint · method · L205-L225 — def test_loading_more_schedules_layout_and_viewport_repaint(self)
- test_icon_replacement_requests_coalesced_repaint · method · L227-L244 — def test_icon_replacement_requests_coalesced_repaint(self)
- test_folder_switch_clears_previous_items_and_thumbnail_cache · method · L246-L258 — def test_folder_switch_clears_previous_items_and_thumbnail_cache(self)
- test_gui_explorer_tracks_active_folder_without_sqlite_writes · method · L260-L274 — def test_gui_explorer_tracks_active_folder_without_sqlite_writes(self)
