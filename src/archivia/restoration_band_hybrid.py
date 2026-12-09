"""Local CPU preview combining independent contextual and spectral estimates."""
from __future__ import annotations

from .restoration_band_context import reconstruct_band_context
from .restoration_band_correction import correct_horizontal_bands
from .restoration_band_residual import measure_band_residual


def preview_band_hybrid(image, geometry, *, period, writable_mask=None,
                        protected_mask=None, strength_percent=75,
                        context_percent=70, direction="adaptive",
                        max_width=12):
    """Return (image, scalar treatment report, residual report).

    The caller must review the proposed geometry on the current source before
    requesting a preview. Both estimates use that same source. Within the
    authorized mask, mix contextual and spectral estimates, then blend once
    with the source. At 100% context this is contextual-only; at 0% it is
    masked spectral attenuation (not the existing unrestricted regional mode).
    If contextual references are invalid, that estimate retains the source;
    its spectral contribution remains limited by the chosen mixing weight.
    No automatic application, model inference, or mutation of inputs.
    """
    import numpy as np

    for value,name in ((strength_percent,"intensity"),(context_percent,"context mix")):
        if type(value) is not int or not 0 <= value <= 100:
            raise ValueError("Expected " + name + " from 0 to 100 percent")
    # Also validate all image and mask invariants for zero strength and
    # spectral-only previews, without running an unused interpolation.
    context_active = strength_percent > 0 and context_percent > 0
    contextual, context = reconstruct_band_context(
        image, geometry, writable_mask=writable_mask,
        protected_mask=protected_mask, strength_percent=100 if context_active else 0,
        direction=direction, max_width=max_width)
    allowed = geometry.copy() if writable_mask is None else writable_mask.copy()
    if protected_mask is not None:
        allowed &= ~protected_mask
    if image.ndim == 3 and image.shape[2] == 4:
        allowed &= image[:,:,3] > 0

    spectral_active = strength_percent > 0 and context_percent < 100 and bool(allowed.any())
    spectral = None
    if spectral_active:
        spectral, _ = correct_horizontal_bands(
            image, period=period, strength=1., protected_mask=protected_mask)
    result = image.copy()
    report = dict(method="hybrid" if 0 < context_percent < 100 else
                  "contextual" if context_percent == 100 else "masked_spectral",
                  strength_percent=strength_percent,context_percent=context_percent,
                  direction=direction,max_width=max_width,
                  geometry_pixels=context["geometry_pixels"],
                  writable_pixels=context["writable_pixels"],
                  excluded_pixels=context["excluded_pixels"],
                  reconstructed_pixels=context["reconstructed_pixels"],
                  skipped_context_pixels=context["skipped_pixels"],
                  directional_pixels=context["directional_pixels"],
                  changed_pixels=0)
    if strength_percent and allowed.any():
        mix = context_percent/100
        strength = strength_percent/100
        # Restrict working arrays to bounded tiles and write RGB only.
        for y in range(0,image.shape[0],128):
            for x in range(0,image.shape[1],1024):
                sl = (slice(y,y+128),slice(x,x+1024))
                selected = allowed[sl]
                if not selected.any():
                    continue
                source_block = image[sl] if image.ndim == 2 else image[sl][:,:,:3]
                context_block = contextual[sl] if image.ndim == 2 else contextual[sl][:,:,:3]
                dst = result[sl] if image.ndim == 2 else result[sl][:,:,:3]
                original = source_block[selected].astype(np.float32)
                if spectral is None:
                    estimate = context_block[selected].astype(np.float32)
                else:
                    spectral_block = spectral[sl] if image.ndim == 2 else spectral[sl][:,:,:3]
                    estimate = spectral_block[selected].astype(np.float32)
                    if context_active:
                        estimate = (1-mix)*estimate + mix*context_block[selected].astype(np.float32)
                adjusted = np.clip(np.rint(original+strength*(estimate-original)),0,255).astype(np.uint8)
                changed = adjusted != source_block[selected]
                if image.ndim == 3:
                    changed = changed.any(axis=1)
                dst[selected] = adjusted
                report["changed_pixels"] += int(changed.sum())
    # Always evaluate the selected original family, including zero strength.
    residual = measure_band_residual(
        image,result,period=period,protected_mask=protected_mask)
    report["period"] = residual["period"]
    return result,report,residual
