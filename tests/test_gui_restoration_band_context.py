"""Qt integration for reviewed periodic masks and local contextual previews."""
import os
import unittest
from pathlib import Path
from unittest.mock import patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
try:
    import numpy as np
    from PySide6.QtWidgets import QApplication, QDialog
    from archivia.gui_restoration import RestorationDialog, REGIONAL_FILTER
    from archivia.restoration_band_hybrid import preview_band_hybrid
except ImportError:
    QApplication = None


@unittest.skipIf(QApplication is None, "Optional GUI/restoration dependencies unavailable")
class ContextualBandGuiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        with patch.object(RestorationDialog, "_start"):
            self.dialog = RestorationDialog(Path("."), Path("synthetic.png"), (0,0))
        self.addCleanup(self.dispose_dialog)
        d = self.dialog
        y = np.arange(480)[:,None]
        x = np.arange(192)[None,:]
        clean = np.rint(100+.025*y+.1*x).astype(np.uint8)
        dirty = clean.copy()
        truth = np.broadcast_to((y%24>=7)&(y%24<11),clean.shape)
        dirty[truth] += 30
        alpha = np.full_like(dirty,255)
        alpha[80:100,80:100] = 0
        d._loaded(np.dstack((dirty,dirty-15,dirty+10,alpha)))
        self.source = d._session.current
        d.filter.setCurrentText(REGIONAL_FILTER)
        d._update_history_buttons()

    def dispose_dialog(self):
        self.dialog._preview_timer.stop()
        self.dialog._ai_clock.stop()
        self.dialog._mask_render_timer.stop()
        QDialog.reject(self.dialog)
        self.dialog.deleteLater()
        self.app.processEvents()

    def dispatch(self, action):
        d = self.dialog
        # Real Qt controls and motors; synchronous dispatch for deterministic tests.
        with patch.object(d,"_start",
                side_effect=lambda operation,callback: callback(operation())) as worker:
            action()
            worker.assert_called_once()
        d._update_history_buttons()

    def select(self, method="contextual"):
        d = self.dialog
        self.dispatch(d.regional_detect.click)
        self.assertIsNone(d.regional_candidates.currentData())
        d.regional_candidates.setCurrentIndex(1)
        self.assertAlmostEqual(d.regional_candidates.currentData(),24,delta=.3)
        d.regional_method.setCurrentIndex(d.regional_method.findData(method))

    def generate(self):
        d = self.dialog
        d.regional_margin.setValue(1)
        self.dispatch(d.regional_mask_button.click)
        self.assertIsNotNone(d._regional_mask_cache)
        self.assertIsNone(d._session.pending)
        self.assertTrue(d.preview.isEnabled())
        return d._regional_mask_cache

    def test_mask_required_and_advanced_controls(self):
        d = self.dialog
        self.assertEqual(d.regional_method.currentData(),"spectral")
        self.assertTrue(d.regional_context_panel.isHidden())
        self.select()
        self.assertFalse(d.regional_context_panel.isHidden())
        self.assertTrue(d.regional_advanced_panel.isHidden())
        d.regional_advanced.click()
        self.assertFalse(d.regional_advanced_panel.isHidden())
        self.assertFalse(d.regional_mix.isEnabled())
        self.assertFalse(d.preview.isEnabled())
        self.assertTrue(d.regional_mask_button.isEnabled())
        with patch.object(d,"_start") as worker:
            d._preview_regional()
            worker.assert_not_called()
        source,period,geometry,writable,report = self.generate()
        self.assertIs(source,self.source)
        self.assertFalse(geometry.flags.writeable)
        self.assertFalse(writable.flags.writeable)
        self.assertEqual(report["status"],"review_required")
        self.assertIsNotNone(d.after._overlay)
        self.assertIn("Revise",d.regional_mask_info.text())
        self.assertFalse(d.apply_button.isEnabled())

    def test_contextual_preview_and_protection(self):
        d = self.dialog
        protected = np.zeros(self.source.shape[:2],dtype=bool)
        protected[120:140,100:120] = True
        d._protection = protected
        original = self.source.copy()
        self.select()
        source,period,geometry,writable,report = self.generate()
        self.assertTrue((geometry & protected).any())
        self.assertFalse((writable & protected).any())
        self.assertFalse((writable & (source[:,:,3]==0)).any())
        self.dispatch(d.preview.click)
        result,name,params = d._session.pending
        expected,_,residual = preview_band_hybrid(
            source,geometry,period=period,writable_mask=writable,
            protected_mask=protected,strength_percent=75,context_percent=100)
        np.testing.assert_array_equal(result,expected)
        np.testing.assert_array_equal(result[~writable],source[~writable])
        np.testing.assert_array_equal(result[:,:,3],source[:,:,3])
        np.testing.assert_array_equal(source,original)
        self.assertEqual(name,REGIONAL_FILTER)
        self.assertEqual(params["band_method"],"contextual")
        self.assertEqual(params["context_percent"],100)
        self.assertEqual(params["band_reduction_percent"],residual["reduction_percent"])
        self.assertGreater(params["reconstructed_pixels"],0)
        self.assertIn("Contextual",d.preview_origin.text())
        self.assertTrue(d.apply_button.isEnabled())
        self.assertTrue(all(type(v) in (int,float,str,bool) for v in params.values()))

    def test_hybrid_preview_and_noncumulative_adjustments(self):
        d = self.dialog
        self.select("hybrid")
        cache = self.generate()
        self.assertTrue(d.regional_mix.isEnabled())
        self.dispatch(d.preview.click)
        self.assertEqual(d._session.pending[2]["context_percent"],70)
        self.assertEqual(d._session.pending[2]["band_method"],"hybrid")
        with patch.object(d,"_start") as worker:
            d.regional_mix.setValue(40)
            d.regional_direction.setCurrentIndex(1)
            d._fields["strength_percent"].setValue(50)
            worker.assert_not_called()
        self.assertIsNone(d._session.pending)
        self.assertIs(d._regional_mask_cache,cache)
        self.assertIsNotNone(d.after._overlay)
        self.assertTrue(d.preview.isEnabled())
        self.assertFalse(d.apply_button.isEnabled())
        self.dispatch(d.preview.click)
        source,period,geometry,writable,_ = cache
        expected,_,_ = preview_band_hybrid(
            source,geometry,period=period,writable_mask=writable,
            strength_percent=50,context_percent=40,direction="vertical")
        result,_,params = d._session.pending
        np.testing.assert_array_equal(result,expected)
        self.assertEqual(params["context_percent"],40)
        self.assertEqual(params["direction"],"vertical")
        self.assertIs(d._session.current,self.source)

    def test_geometry_changes_require_new_mask(self):
        d = self.dialog
        self.select()
        self.generate()
        self.dispatch(d.preview.click)
        period = d.regional_candidates.currentData()
        d.regional_width.setValue(4)
        self.assertIsNone(d._regional_mask_cache)
        self.assertIsNone(d._session.pending)
        self.assertIsNone(d.after._overlay)
        self.assertFalse(d.preview.isEnabled())
        self.assertEqual(d.regional_candidates.currentData(),period)
        self.generate()
        d.regional_margin.setValue(0)
        self.assertIsNone(d._regional_mask_cache)
        self.assertFalse(d.preview.isEnabled())
        self.generate()
        d.regional_candidates.setCurrentIndex(0)
        self.assertIsNone(d._regional_mask_cache)
        self.assertFalse(d.regional_mask_button.isEnabled())

    def test_method_switch_and_protection_invalidate_mask(self):
        d = self.dialog
        self.select()
        self.generate()
        d.regional_method.setCurrentIndex(d.regional_method.findData("hybrid"))
        self.assertIsNone(d._regional_mask_cache)
        self.assertFalse(d.preview.isEnabled())
        self.generate()
        d.protect_mode.setCurrentIndex(1)
        self.assertIsNone(d._regional_mask_cache)
        self.assertIsNone(d.regional_candidates.currentData())
        self.assertFalse(d.preview.isEnabled())
        d.protect_mode.setCurrentIndex(0)
        self.select("hybrid")
        self.generate()
        d.filter.setCurrentText("Linhas horizontais (FFT)")
        self.assertIsNone(d._regional_mask_cache)
        self.assertIsNone(d.after._overlay)

    def test_discard_apply_undo_redo(self):
        d = self.dialog
        self.select()
        cache = self.generate()
        self.dispatch(d.preview.click)
        d._reset()
        self.assertIs(d._regional_mask_cache,cache)
        self.assertIsNone(d._session.pending)
        self.assertIsNotNone(d.after._overlay)
        self.dispatch(d.preview.click)
        expected = d._session.pending[0].copy()
        d._apply()
        self.assertIsNone(d._regional_mask_cache)
        self.assertIsNone(d.regional_candidates.currentData())
        np.testing.assert_array_equal(d._session.current,expected)
        self.assertEqual(d._session.history[-1][1]["band_method"],"contextual")
        d._undo()
        np.testing.assert_array_equal(d._session.current,self.source)
        d._redo()
        np.testing.assert_array_equal(d._session.current,expected)
        self.assertFalse(d.preview.isEnabled())

    def test_delayed_mask_and_preview_are_rejected(self):
        d = self.dialog
        self.select()
        with patch.object(d,"_start") as worker:
            d._generate_regional_mask()
            operation,callback = worker.call_args.args
        payload = operation()
        d.regional_margin.setValue(1)
        callback(payload)
        self.assertIsNone(d._regional_mask_cache)
        self.assertFalse(d.preview.isEnabled())
        self.generate()
        with patch.object(d,"_start") as worker:
            d._preview_regional()
            operation,callback = worker.call_args.args
        payload = operation()
        d.regional_width.setValue(4)
        callback(payload)
        self.assertIsNone(d._session.pending)
        self.assertFalse(d.apply_button.isEnabled())

    def test_unavailable_narrow_profile(self):
        d = self.dialog
        y = np.arange(480)[:,None]
        gray = np.broadcast_to(np.rint(120+20*np.sin(2*np.pi*y/24)),
                                  (480,192)).astype(np.uint8)
        d._loaded(np.repeat(gray[:,:,None],3,axis=2))
        self.select()
        self.dispatch(d.regional_mask_button.click)
        self.assertIsNone(d._regional_mask_cache)
        self.assertIn("faixa estreita",d.regional_mask_info.text())
        self.assertFalse(d.preview.isEnabled())
        d.regional_method.setCurrentIndex(0)
        self.assertTrue(d.preview.isEnabled())

    def test_busy_blocks_mask_and_preview(self):
        d = self.dialog
        self.select("hybrid")
        self.generate()
        d._worker = object()
        try:
            d._update_history_buttons()
            self.assertFalse(d.regional_mask_button.isEnabled())
            self.assertFalse(d.preview.isEnabled())
            with patch.object(d,"_start") as worker:
                d._generate_regional_mask()
                d._preview_regional()
                worker.assert_not_called()
        finally:
            d._worker = None
            d._update_history_buttons()
