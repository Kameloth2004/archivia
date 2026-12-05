# tests/test_restoration_band_residual.py

- BandResidualTests · class · L15-L104 — class BandResidualTests(unittest.TestCase)
- setUp · method · L16-L19 — def setUp(self)
- image · method · L21-L23 — def image(self, amplitude=0, period=24)
- measure · method · L25-L26 — def measure(self, before, after, **options)
- test_unchanged_exact_zero_and_no_mutation · method · L28-L36 — def test_unchanged_exact_zero_and_no_mutation(self)
- test_known_amplitude_reduction · method · L38-L43 — def test_known_amplitude_reduction(self)
- test_nearly_removed_pattern_still_measurable · method · L45-L50 — def test_nearly_removed_pattern_still_measurable(self)
- test_amplification_and_phase_inversion · method · L52-L57 — def test_amplification_and_phase_inversion(self)
- test_regional_rms_aggregation · method · L59-L66 — def test_regional_rms_aggregation(self)
- test_harmonics_are_included_even_after_correction · method · L68-L74 — def test_harmonics_are_included_even_after_correction(self)
- test_protection_transparency_and_equal_sampling · method · L76-L91 — def test_protection_transparency_and_equal_sampling(self)
- test_reject_incompatible_input_and_unsupported_period · method · L93-L104 — def test_reject_incompatible_input_and_unsupported_period(self)
