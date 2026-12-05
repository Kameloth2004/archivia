# src/archivia/restoration_band_context.py

## Símbolos

- src/archivia/restoration_band_context.py [src/archivia/restoration_band_context.py:L1-L164]
- src/archivia/restoration_band_context.py#_directional_estimate [src/archivia/restoration_band_context.py:L7-L48]
- src/archivia/restoration_band_context.py#_directional_estimate.patch_cost [src/archivia/restoration_band_context.py:L14-L27]
- src/archivia/restoration_band_context.py#reconstruct_band_context [src/archivia/restoration_band_context.py:L51-L163]

## Relações de saída

- src/archivia/restoration_band_context.py [src/archivia/restoration_band_context.py:L1-L164] --contains (extracted)--> src/archivia/restoration_band_context.py#_directional_estimate [src/archivia/restoration_band_context.py:L7-L48]
- src/archivia/restoration_band_context.py [src/archivia/restoration_band_context.py:L1-L164] --contains (extracted)--> src/archivia/restoration_band_context.py#reconstruct_band_context [src/archivia/restoration_band_context.py:L51-L163]
- src/archivia/restoration_band_context.py [src/archivia/restoration_band_context.py:L1-L164] --imports (extracted)--> .restoration_band_diagnostics [referência não resolvida]
- src/archivia/restoration_band_context.py#_directional_estimate [src/archivia/restoration_band_context.py:L7-L48] --calls (extracted)--> src/archivia/restoration_band_context.py#_directional_estimate.patch_cost [src/archivia/restoration_band_context.py:L14-L27]
- src/archivia/restoration_band_context.py#_directional_estimate [src/archivia/restoration_band_context.py:L7-L48] --contains (extracted)--> src/archivia/restoration_band_context.py#_directional_estimate.patch_cost [src/archivia/restoration_band_context.py:L14-L27]
- src/archivia/restoration_band_context.py#reconstruct_band_context [src/archivia/restoration_band_context.py:L51-L163] --calls (extracted)--> src/archivia/restoration_band_context.py#_directional_estimate [src/archivia/restoration_band_context.py:L7-L48]

## Relações de entrada

- src/archivia/restoration_band_context.py [src/archivia/restoration_band_context.py:L1-L164] --contains (extracted)--> src/archivia/restoration_band_context.py#_directional_estimate [src/archivia/restoration_band_context.py:L7-L48]
- src/archivia/restoration_band_context.py [src/archivia/restoration_band_context.py:L1-L164] --contains (extracted)--> src/archivia/restoration_band_context.py#reconstruct_band_context [src/archivia/restoration_band_context.py:L51-L163]
- src/archivia/restoration_band_context.py#_directional_estimate [src/archivia/restoration_band_context.py:L7-L48] --calls (extracted)--> src/archivia/restoration_band_context.py#_directional_estimate.patch_cost [src/archivia/restoration_band_context.py:L14-L27]
- src/archivia/restoration_band_context.py#_directional_estimate [src/archivia/restoration_band_context.py:L7-L48] --contains (extracted)--> src/archivia/restoration_band_context.py#_directional_estimate.patch_cost [src/archivia/restoration_band_context.py:L14-L27]
- src/archivia/restoration_band_context.py#reconstruct_band_context [src/archivia/restoration_band_context.py:L51-L163] --calls (extracted)--> src/archivia/restoration_band_context.py#_directional_estimate [src/archivia/restoration_band_context.py:L7-L48]
- src/archivia/restoration_band_hybrid.py#preview_band_hybrid [src/archivia/restoration_band_hybrid.py:L9-L90] --calls (inferred)--> src/archivia/restoration_band_context.py#reconstruct_band_context [src/archivia/restoration_band_context.py:L51-L163]
- tests/test_restoration_band_context.py#BandContextTests.test_automatic_proposal_pipeline [tests/test_restoration_band_context.py:L101-L113] --calls (inferred)--> src/archivia/restoration_band_context.py#reconstruct_band_context [src/archivia/restoration_band_context.py:L51-L163]
- tests/test_restoration_band_context.py#BandContextTests.test_edge_and_wide_runs_skipped [tests/test_restoration_band_context.py:L78-L89] --calls (inferred)--> src/archivia/restoration_band_context.py#reconstruct_band_context [src/archivia/restoration_band_context.py:L51-L163]
- tests/test_restoration_band_context.py#BandContextTests.test_gradient_rgb_and_unchanged_exterior [tests/test_restoration_band_context.py:L23-L31] --calls (inferred)--> src/archivia/restoration_band_context.py#reconstruct_band_context [src/archivia/restoration_band_context.py:L51-L163]
- tests/test_restoration_band_context.py#BandContextTests.test_grayscale_and_intensity [tests/test_restoration_band_context.py:L33-L42] --calls (inferred)--> src/archivia/restoration_band_context.py#reconstruct_band_context [src/archivia/restoration_band_context.py:L51-L163]
- tests/test_restoration_band_context.py#BandContextTests.test_invalid_endpoints_skip_without_searching [tests/test_restoration_band_context.py:L58-L67] --calls (inferred)--> src/archivia/restoration_band_context.py#reconstruct_band_context [src/archivia/restoration_band_context.py:L51-L163]
- tests/test_restoration_band_context.py#BandContextTests.test_protected_and_transparent_damage_not_reference [tests/test_restoration_band_context.py:L44-L56] --calls (inferred)--> src/archivia/restoration_band_context.py#reconstruct_band_context [src/archivia/restoration_band_context.py:L51-L163]
- tests/test_restoration_band_context.py#BandContextTests.test_restricted_writes_do_not_split_geometry [tests/test_restoration_band_context.py:L69-L76] --calls (inferred)--> src/archivia/restoration_band_context.py#reconstruct_band_context [src/archivia/restoration_band_context.py:L51-L163]
- tests/test_restoration_band_context.py#BandContextTests.test_tile_boundaries [tests/test_restoration_band_context.py:L91-L99] --calls (inferred)--> src/archivia/restoration_band_context.py#reconstruct_band_context [src/archivia/restoration_band_context.py:L51-L163]
- tests/test_restoration_band_context.py#BandContextTests.test_validation [tests/test_restoration_band_context.py:L115-L123] --calls (inferred)--> src/archivia/restoration_band_context.py#reconstruct_band_context [src/archivia/restoration_band_context.py:L51-L163]
- tests/test_restoration_band_directional.py#BandDirectionalTests.test_diagonal_edges [tests/test_restoration_band_directional.py:L21-L30] --calls (inferred)--> src/archivia/restoration_band_context.py#reconstruct_band_context [src/archivia/restoration_band_context.py:L51-L163]
- tests/test_restoration_band_directional.py#BandDirectionalTests.test_flat_and_vertical_edges [tests/test_restoration_band_directional.py:L32-L37] --calls (inferred)--> src/archivia/restoration_band_context.py#reconstruct_band_context [src/archivia/restoration_band_context.py:L51-L163]
- tests/test_restoration_band_directional.py#BandDirectionalTests.test_invalid_reference_skips [tests/test_restoration_band_directional.py:L55-L63] --calls (inferred)--> src/archivia/restoration_band_context.py#reconstruct_band_context [src/archivia/restoration_band_context.py:L51-L163]
- tests/test_restoration_band_directional.py#BandDirectionalTests.test_protected_directional_patches_fall_back [tests/test_restoration_band_directional.py:L65-L73] --calls (inferred)--> src/archivia/restoration_band_context.py#reconstruct_band_context [src/archivia/restoration_band_context.py:L51-L163]
- tests/test_restoration_band_directional.py#BandDirectionalTests.test_rgb_and_alpha [tests/test_restoration_band_directional.py:L39-L53] --calls (inferred)--> src/archivia/restoration_band_context.py#reconstruct_band_context [src/archivia/restoration_band_context.py:L51-L163]
- tests/test_restoration_band_directional.py#BandDirectionalTests.test_tile_boundary_consistency [tests/test_restoration_band_directional.py:L75-L84] --calls (inferred)--> src/archivia/restoration_band_context.py#reconstruct_band_context [src/archivia/restoration_band_context.py:L51-L163]
- tests/test_restoration_band_directional.py#BandDirectionalTests.test_validation_and_zero_strength [tests/test_restoration_band_directional.py:L86-L93] --calls (inferred)--> src/archivia/restoration_band_context.py#reconstruct_band_context [src/archivia/restoration_band_context.py:L51-L163]
- tests/test_restoration_band_hybrid.py#BandHybridTests.test_context_endpoint [tests/test_restoration_band_hybrid.py:L30-L35] --calls (inferred)--> src/archivia/restoration_band_context.py#reconstruct_band_context [src/archivia/restoration_band_context.py:L51-L163]
- tests/test_restoration_band_hybrid.py#BandHybridTests.test_independent_estimates_and_single_blend [tests/test_restoration_band_hybrid.py:L45-L55] --calls (inferred)--> src/archivia/restoration_band_context.py#reconstruct_band_context [src/archivia/restoration_band_context.py:L51-L163]
