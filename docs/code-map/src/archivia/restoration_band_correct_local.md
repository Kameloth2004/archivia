# src/archivia/restoration_band_correct_local.py

- _coefficient_nodes · function · L9-L21 — def _coefficient_nodes(values, active)
- _axis_weights · function · L24-L30 — def _axis_weights(start, stop, cell_start, cell_stop)
- _wave · function · L33-L37 — def _wave(nodes, iy, ix, wy, wx, phase)
- _fixed_measurement · function · L40-L82 — def _fixed_measurement(image, diagnosis, active, excluded, *, backend="auto")
- preview_local_band_correction · function · L85-L117 — def preview_local_band_correction(image, *, period, strength_percent=75, correct_luma=True, correct_chroma=True, protected_mask=None, selection_mask=None, columns=8, max_rows=8, max_shift=12, refine_persistent=False, backend="auto")
- _correct_local · function · L120-L242 — def _correct_local(image, *, diagnosis, strength_percent, correct_luma, correct_chroma, protected_mask, selection_mask, max_shift, refine_persistent=False, allowed_components=None, backend="auto")
- _refine_persistent · function · L245-L318 — def _refine_persistent(source, first, report, diagnosis, active, protected, selection)
