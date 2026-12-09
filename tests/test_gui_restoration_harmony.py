"""Qt integration tests with synthetic pixels and synchronous test callbacks."""
import os
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
try:
    import numpy as np
    import cv2
    from PySide6.QtWidgets import QApplication, QDialog
    from archivia.gui_restoration import RestorationDialog
    from archivia.restoration_ai_harmonize import harmonize_local
    from archivia.restoration_ai_lama_masks import compose_inpainting
    from archivia.restoration_diagnostics import preview_difference
except ImportError:
    QApplication = None


@unittest.skipIf(QApplication is None, "Optional GUI/restoration dependencies unavailable")
class HarmonyGuiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        # The real dialog and widgets are used. Only file loading and the
        # asynchronous worker dispatch are replaced by deterministic fixtures.
        with patch.object(RestorationDialog, "_start"):
            self.dialog = RestorationDialog(Path("."), Path("synthetic.png"), (0, 0))
        self.addCleanup(self.dispose_dialog)
        d = self.dialog
        image = np.full((48,64,4), (122,113,105,173), dtype=np.uint8)
        image[20,28,3] = 0
        d._loaded(image)
        self.source = d._session.current
        self.mask = np.zeros(image.shape[:2],dtype=bool)
        self.mask[20:24,28:32] = True
        self.mask[20,28] = False
        self.mask[20,29] = False
        self.protection = np.zeros_like(self.mask)
        self.protection[20,29] = True
        self.neural = self.source.copy()
        self.neural[self.mask,:3] = (151,126,99)
        self.params = dict(source="ai_local", model="lama", factor=1, feather=2,
            masked_pixels=int(self.mask.sum()), crop_width=64, crop_height=48,
            device="cpu", load_seconds=0., inference_seconds=0.,
            elapsed_seconds=0., model_changed_percent=1.)
        self.load_preview()

    def dispose_dialog(self):
        self.dialog._preview_timer.stop()
        self.dialog._ai_clock.stop()
        QDialog.reject(self.dialog)
        self.dialog.deleteLater()
        self.app.processEvents()

    def load_preview(self, model="lama"):
        d = self.dialog
        params = dict(self.params, model=model)
        raw = compose_inpainting(self.source,self.neural,self.mask,feather=2)
        metrics = preview_difference(self.source,raw)
        initial = dict(params,intensity=100,
            effective_changed_percent=metrics["changed_percent"],
            effective_mean=metrics["mean"],effective_maximum=metrics["maximum"])
        d._harmony_reference_excluded = self.protection.copy()
        d._ai_trace = Mock()
        with patch.object(d,"_refresh_ai_trace"):
            d._show_ai_result((self.source,self.neural,self.mask,params,raw,metrics,initial))
        d._update_history_buttons()
        self.assertIsNotNone(d._session.pending)

    def refresh(self, enabled=True, strength=80):
        d = self.dialog
        d.harmony_enabled.setChecked(enabled)
        d.harmony_strength.setValue(strength)
        with patch.object(d, "_start",
                side_effect=lambda operation, callback: callback(operation())) as dispatch:
            d.harmony_apply.click()
            dispatch.assert_called_once()

    def expected(self, strength=80, intensity=100):
        adjusted,_ = harmonize_local(self.source,self.neural,self.mask,
            strength=strength,reference_excluded=self.protection)
        return compose_inpainting(self.source,adjusted,self.mask,
            feather=2,intensity=intensity)

    def test_initial_controls_and_model_visibility(self):
        d = self.dialog
        self.assertFalse(d.harmony_panel.isHidden())
        self.assertFalse(d.harmony_enabled.isChecked())
        self.assertEqual(d.harmony_strength.value(),80)
        self.assertEqual(d.harmony_radius.value(),8)
        self.assertTrue(d.harmony_luminosity.isChecked())
        self.assertTrue(d.harmony_chroma.isChecked())
        self.assertTrue(d.harmony_apply.isEnabled())
        self.load_preview("kandinsky-imagesr")
        self.assertTrue(d.harmony_panel.isHidden())
        with patch.object(d,"_start") as dispatch:
            d._refresh_harmony()
            dispatch.assert_not_called()

    def test_refresh_from_raw_and_disable_restores_preview(self):
        d = self.dialog
        raw = d._session.pending[0].copy()
        original = self.neural.copy()
        self.refresh(strength=80)
        first = d._session.pending[0].copy()
        np.testing.assert_array_equal(first,self.expected())
        self.assertFalse(np.array_equal(first,raw))
        self.refresh(strength=80)
        np.testing.assert_array_equal(d._session.pending[0],first)
        self.refresh(strength=40)
        np.testing.assert_array_equal(d._session.pending[0],self.expected(40))
        self.refresh(enabled=False)
        np.testing.assert_array_equal(d._session.pending[0],raw)
        np.testing.assert_array_equal(self.neural,original)
        self.assertIs(d._ai_cache[1],self.neural)

    def test_intensity_reuses_harmony_and_preserves_protection(self):
        d = self.dialog
        self.refresh()
        with patch("archivia.gui_restoration.harmonize_local") as motor, patch.object(d,"_start") as dispatch:
            d.ai_intensity_value.setValue(45)
            motor.assert_not_called()
            dispatch.assert_not_called()
        self.assertEqual(d.ai_intensity_slider.value(),45)
        out,_,params = d._session.pending
        np.testing.assert_array_equal(out,self.expected(intensity=45))
        np.testing.assert_array_equal(out[~self.mask],self.source[~self.mask])
        np.testing.assert_array_equal(out[:,:,3],self.source[:,:,3])
        self.assertEqual(params["intensity"],45)
        self.assertEqual(params["harmony_strength"],80)

    def test_apply_records_parameters_and_clears_cache(self):
        d = self.dialog
        self.refresh()
        expected = d._session.pending[0].copy()
        d._apply()
        np.testing.assert_array_equal(d._session.current,expected)
        self.assertIsNone(d._session.pending)
        self.assertIsNone(d._ai_cache)
        self.assertIsNone(d._harmony_cache)
        self.assertIsNone(d._harmony_reference_excluded)
        self.assertTrue(d.harmony_panel.isHidden())
        self.assertEqual(d._session.history[-1][1]["harmony_strength"],80)
        d._undo()
        np.testing.assert_array_equal(d._session.current,self.source)

    def test_discard_and_delayed_callback(self):
        d = self.dialog
        d.harmony_enabled.setChecked(True)
        with patch.object(d,"_start") as dispatch:
            d._refresh_harmony()
            operation,callback = dispatch.call_args.args
        payload = operation()
        d._invalidate_pending()
        callback(payload)
        self.assertIsNone(d._session.pending)
        self.assertIsNone(d._harmony_cache)
        self.assertTrue(d.harmony_panel.isHidden())
        np.testing.assert_array_equal(d._session.current,self.source)

    def test_busy_worker_does_not_start_another_refresh(self):
        d = self.dialog
        previous = d._session.pending
        d._worker = object()
        try:
            d._update_history_buttons()
            self.assertFalse(d.harmony_apply.isEnabled())
            self.assertFalse(d.ai_intensity_value.isEnabled())
            with patch.object(d,"_start") as dispatch:
                d._refresh_harmony()
                dispatch.assert_not_called()
            self.assertIs(d._session.pending,previous)
        finally:
            d._worker = None
            d._update_history_buttons()
