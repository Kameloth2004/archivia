# tests/test_restoration_ai_upscale.py

- FakePipeline · class · L21-L27 — class FakePipeline
- __init__ · method · L22-L24 — def __init__(self, baked=False)
- __call__ · method · L26-L27 — def __call__(self, image, upscale_factor=1, creativity=0, overlap=.25, tile_batch_size=1)
- ContractTests · class · L30-L68 — class ContractTests(unittest.TestCase)
- test_pipeline_factors_and_options · method · L31-L34 — def test_pipeline_factors_and_options(self)
- test_baked_batch_restriction · method · L36-L38 — def test_baked_batch_restriction(self)
- test_unsupported_factor · method · L40-L42 — def test_unsupported_factor(self)
- test_report_validation · method · L44-L59 — def test_report_validation(self)
- test_request_limits · method · L61-L68 — def test_request_limits(self)
- UpscaleTests · class · L72-L118 — class UpscaleTests(unittest.TestCase)
- test_protection_alpha_and_independent_session · method · L73-L93 — def test_protection_alpha_and_independent_session(self)
- test_wrong_dimensions_and_mask · method · L95-L101 — def test_wrong_dimensions_and_mask(self)
- test_full_resolution_png_export · method · L103-L118 — def test_full_resolution_png_export(self)
