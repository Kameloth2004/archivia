"""Pure diagnostic helpers; no Qt, files or automatic filter application."""
import math


def measured_period(y1, y2, lines):
    if type(lines) is not int or lines < 2:
        raise ValueError("Conte pelo menos duas linhas, incluindo as extremidades.")
    if not math.isfinite(y1) or not math.isfinite(y2):
        raise ValueError("Coordenadas inválidas.")
    period = abs(y2 - y1) / (lines - 1)
    if period <= 2:
        raise ValueError("O período deve ser maior que 2 pixels.")
    return period


def preview_difference(original, preview):
    import numpy as np
    if original.shape != preview.shape or original.dtype != np.uint8 or preview.dtype != np.uint8:
        raise ValueError("Imagens incompatíveis.")
    if original.ndim != 3 or original.shape[2] not in (3, 4):
        raise ValueError("Expected RGB or RGBA")
    # Ignore invisible pixels, measure RGB only; chunk rows to limit RAM.
    changed = total = count = 0
    maximum = 0
    for y in range(0, original.shape[0], 128):
        a, b = original[y:y+128], preview[y:y+128]
        diff = np.abs(a[:, :, :3].astype(np.int16) - b[:, :, :3].astype(np.int16))
        if a.shape[2] == 4:
            diff = diff[a[:, :, 3] > 0]
        else:
            diff = diff.reshape(-1, 3)
        count += len(diff)
        changed += int(np.count_nonzero(np.any(diff != 0, axis=1)))
        total += int(diff.sum())
        maximum = max(maximum, int(diff.max()) if diff.size else 0)
    return {"changed_percent": 100 * changed / count if count else 0.0,
            "mean": total / (3 * count) if count else 0.0,
            "maximum": maximum}
