# tests/test_duplicate_basename_queue_v2.py

- AmbiguousBasenameQueueTests · class · L11-L94 — class AmbiguousBasenameQueueTests(unittest.TestCase)
- setUp · method · L12-L26 — def setUp(self)
- tearDown · method · L28-L30 — def tearDown(self)
- test_plan_blocks_all_ambiguous_sources_and_moves_remaining · method · L32-L54 — def test_plan_blocks_all_ambiguous_sources_and_moves_remaining(self)
- test_legacy_plan_ambiguous_item_is_safe_block_not_fatal_error · method · L56-L77 — def test_legacy_plan_ambiguous_item_is_safe_block_not_fatal_error(self): # Representa a prévia anterior da V2, em que a primeira ocorrência # era proposta e somente as posteriores eram marcadas bloqueadas.
- test_batch_also_continues_after_safe_ambiguity · method · L79-L94 — def test_batch_also_continues_after_safe_ambiguity(self)
