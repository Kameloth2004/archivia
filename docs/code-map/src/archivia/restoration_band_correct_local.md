# src/archivia/restoration_band_correct_local.py

- _coefficient_nodes · function · L7-L19 — def _coefficient_nodes(values, active)
- _axis_weights · function · L22-L28 — def _axis_weights(start, stop, cell_start, cell_stop)
- _wave · function · L31-L35 — def _wave(nodes, iy, ix, wy, wx, phase)
- _fixed_measurement · function · L38-L80 — def _fixed_measurement(image, diagnosis, active, excluded)
- preview_local_band_correction · function · L83-L114 — def preview_local_band_correction(image, *, period, strength_percent=75, correct_luma=True, correct_chroma=True, protected_mask=None, selection_mask=None, columns=8, max_rows=8, max_shift=12, refine_persistent=False)
- _correct_local · function · L117-L237 — def _correct_local(image, *, diagnosis, strength_percent, correct_luma, correct_chroma, protected_mask, selection_mask, max_shift, refine_persistent=False, allowed_components=None)
- _refine_persistent · function · L240-L313 — def _refine_persistent(source, first, report, diagnosis, active, protected, selection)
