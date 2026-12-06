# src/archivia/restoration_band_hybrid.py

## Símbolos

- src/archivia/restoration_band_hybrid.py [src/archivia/restoration_band_hybrid.py:L1-L91]
- src/archivia/restoration_band_hybrid.py#preview_band_hybrid [src/archivia/restoration_band_hybrid.py:L9-L90]

## Relações de saída

- src/archivia/restoration_band_hybrid.py [src/archivia/restoration_band_hybrid.py:L1-L91] --contains (extracted)--> src/archivia/restoration_band_hybrid.py#preview_band_hybrid [src/archivia/restoration_band_hybrid.py:L9-L90]
- src/archivia/restoration_band_hybrid.py [src/archivia/restoration_band_hybrid.py:L1-L91] --imports (extracted)--> .restoration_band_context [referência não resolvida]
- src/archivia/restoration_band_hybrid.py [src/archivia/restoration_band_hybrid.py:L1-L91] --imports (extracted)--> .restoration_band_correction [referência não resolvida]
- src/archivia/restoration_band_hybrid.py [src/archivia/restoration_band_hybrid.py:L1-L91] --imports (extracted)--> .restoration_band_residual [referência não resolvida]
- src/archivia/restoration_band_hybrid.py#preview_band_hybrid [src/archivia/restoration_band_hybrid.py:L9-L90] --calls (inferred)--> src/archivia/restoration_band_context.py#reconstruct_band_context [src/archivia/restoration_band_context.py:L51-L163]
- src/archivia/restoration_band_hybrid.py#preview_band_hybrid [src/archivia/restoration_band_hybrid.py:L9-L90] --calls (inferred)--> src/archivia/restoration_band_correction.py#correct_horizontal_bands [src/archivia/restoration_band_correction.py:L26-L130]
- src/archivia/restoration_band_hybrid.py#preview_band_hybrid [src/archivia/restoration_band_hybrid.py:L9-L90] --calls (inferred)--> src/archivia/restoration_band_residual.py#measure_band_residual [src/archivia/restoration_band_residual.py:L9-L64]

## Relações de entrada

- src/archivia/gui_restoration.py#RestorationDialog._preview_regional.operation [src/archivia/gui_restoration.py:L1761-L1785] --calls (inferred)--> src/archivia/restoration_band_hybrid.py#preview_band_hybrid [src/archivia/restoration_band_hybrid.py:L9-L90]
- src/archivia/restoration_band_hybrid.py [src/archivia/restoration_band_hybrid.py:L1-L91] --contains (extracted)--> src/archivia/restoration_band_hybrid.py#preview_band_hybrid [src/archivia/restoration_band_hybrid.py:L9-L90]
- tests/test_gui_restoration_band_context.py#ContextualBandGuiTests.test_contextual_preview_and_protection [tests/test_gui_restoration_band_context.py:L99-L126] --calls (inferred)--> src/archivia/restoration_band_hybrid.py#preview_band_hybrid [src/archivia/restoration_band_hybrid.py:L9-L90]
- tests/test_gui_restoration_band_context.py#ContextualBandGuiTests.test_hybrid_preview_and_noncumulative_adjustments [tests/test_gui_restoration_band_context.py:L128-L155] --calls (inferred)--> src/archivia/restoration_band_hybrid.py#preview_band_hybrid [src/archivia/restoration_band_hybrid.py:L9-L90]
- tests/test_restoration_band_hybrid.py#BandHybridTests.preview [tests/test_restoration_band_hybrid.py:L27-L28] --calls (inferred)--> src/archivia/restoration_band_hybrid.py#preview_band_hybrid [src/archivia/restoration_band_hybrid.py:L9-L90]
- tests/test_restoration_band_hybrid.py#BandHybridTests.test_rgba_and_protection [tests/test_restoration_band_hybrid.py:L73-L88] --calls (inferred)--> src/archivia/restoration_band_hybrid.py#preview_band_hybrid [src/archivia/restoration_band_hybrid.py:L9-L90]
- tests/test_restoration_band_hybrid.py#BandHybridTests.test_validation [tests/test_restoration_band_hybrid.py:L106-L113] --calls (inferred)--> src/archivia/restoration_band_hybrid.py#preview_band_hybrid [src/archivia/restoration_band_hybrid.py:L9-L90]
