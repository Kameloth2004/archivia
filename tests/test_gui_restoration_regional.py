"""Qt integration tests for regional band analysis with synthetic images."""
import os
import unittest
from pathlib import Path
from unittest.mock import patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
try:
    import numpy as np
    from PySide6.QtWidgets import QApplication, QDialog
    from archivia.gui_restoration import RestorationDialog, REGIONAL_FILTER
except ImportError:
    QApplication = None


@unittest.skipIf(QApplication is None, "Optional GUI/restoration dependencies unavailable")
class RegionalGuiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        with patch.object(RestorationDialog, "_start"):
            self.dialog = RestorationDialog(Path("."), Path("synthetic.png"), (0,0))
        self.addCleanup(self.dispose_dialog)
        d = self.dialog
        y = np.arange(360)[:,None]
        x = np.arange(192)[None,:]
        gray = np.rint(85+.08*y+.15*x+18*np.sin(2*np.pi*y/24)).astype(np.uint8)
        alpha = np.full(gray.shape,255,dtype=np.uint8)
        alpha[:,:24] = 0
        image = np.dstack((gray,gray,gray,alpha))
        d._loaded(image)
        self.source = d._session.current
        d.filter.setCurrentText(REGIONAL_FILTER)
        d._update_history_buttons()

    def dispose_dialog(self):
        self.dialog._preview_timer.stop()
        self.dialog._ai_clock.stop()
        QDialog.reject(self.dialog)
        self.dialog.deleteLater()
        self.app.processEvents()

    def dispatch(self, action):
        d = self.dialog
        # Real widgets and numerical motors; replace only worker dispatch.
        with patch.object(d,"_start",
                side_effect=lambda operation,callback: callback(operation())) as worker:
            action()
            worker.assert_called_once()
        d._update_history_buttons()

    def analyze(self):
        d = self.dialog
        self.dispatch(d.regional_detect.click)
        self.assertGreater(d.regional_candidates.count(),1)
        self.assertIsNone(d.regional_candidates.currentData())
        self.assertFalse(d.preview.isEnabled())
        d.regional_candidates.setCurrentIndex(1)
        self.assertAlmostEqual(d.regional_candidates.currentData(),24,delta=.3)
        self.assertTrue(d.preview.isEnabled())

    def test_controls_and_explicit_candidate_selection(self):
        d = self.dialog
        self.assertFalse(d.regional_panel.isHidden())
        self.assertTrue(d.fft_panel.isHidden())
        self.assertTrue(d.live_preview.isHidden())
        self.assertEqual(d._fields["strength_percent"].value(),75)
        self.assertFalse(d.preview.isEnabled())
        self.assertFalse(d.apply_button.isEnabled())
        with patch.object(d,"_start") as worker:
            d._preview_regional()
            worker.assert_not_called()
        self.analyze()
        self.assertIn("Espaçamento",d.regional_details.text())
        self.assertIsNone(d._session.pending)

    def test_preview_protection_metrics_and_unchanged_input(self):
        d = self.dialog
        protected = np.zeros(self.source.shape[:2],dtype=bool)
        protected[80:100,80:100] = True
        d._protection = protected
        before = self.source.copy()
        self.analyze()
        self.dispatch(d.preview.click)
        result,name,params = d._session.pending
        self.assertEqual(name,REGIONAL_FILTER)
        self.assertEqual(params["strength_percent"],75)
        self.assertEqual(params["pixels_protegidos"],400)
        self.assertGreater(params["band_reduction_percent"],50)
        self.assertIn("redução do padrão",d.preview_origin.text())
        np.testing.assert_array_equal(result[protected],before[protected])
        np.testing.assert_array_equal(result[before[:,:,3]==0],before[before[:,:,3]==0])
        np.testing.assert_array_equal(result[:,:,3],before[:,:,3])
        np.testing.assert_array_equal(d._session.current,before)
        self.assertTrue(d.apply_button.isEnabled())
        self.assertTrue(all(type(v) in (int,float,str,bool) for v in params.values()))

    def test_intensity_invalidates_preview_without_reanalysis(self):
        d = self.dialog
        self.analyze()
        period = d.regional_candidates.currentData()
        self.dispatch(d.preview.click)
        first = d._session.pending[2]["band_reduction_percent"]
        with patch.object(d,"_start") as worker:
            d._fields["strength_percent"].setValue(25)
            worker.assert_not_called()
        self.assertIsNone(d._session.pending)
        self.assertFalse(d.apply_button.isEnabled())
        self.assertEqual(d.regional_candidates.currentData(),period)
        self.assertFalse(d._preview_requests.queued)
        self.dispatch(d.preview.click)
        self.assertLess(d._session.pending[2]["band_reduction_percent"],first)
        d._reset()
        self.assertIsNone(d._session.pending)
        self.assertEqual(d.regional_candidates.currentData(),period)
        self.assertTrue(d.preview.isEnabled())

    def test_apply_undo_redo_clear_diagnosis(self):
        d = self.dialog
        self.analyze()
        self.dispatch(d.preview.click)
        expected = d._session.pending[0].copy()
        d._apply()
        np.testing.assert_array_equal(d._session.current,expected)
        self.assertEqual(d._session.history[-1][0],REGIONAL_FILTER)
        self.assertIn("band_reduction_percent",d._session.history[-1][1])
        self.assertIsNone(d.regional_candidates.currentData())
        self.assertFalse(d.preview.isEnabled())
        d._undo()
        np.testing.assert_array_equal(d._session.current,self.source)
        self.analyze()
        d._redo()
        self.assertIsNone(d.regional_candidates.currentData())
        np.testing.assert_array_equal(d._session.current,expected)

    def test_protection_change_and_tool_switch_clear_diagnosis(self):
        d = self.dialog
        self.analyze()
        self.dispatch(d.preview.click)
        d.protect_mode.setCurrentIndex(1)
        self.assertIsNone(d.regional_candidates.currentData())
        self.assertIsNone(d._session.pending)
        self.assertFalse(d.preview.isEnabled())
        d.protect_mode.setCurrentIndex(0)
        self.analyze()
        d.filter.setCurrentText("Linhas horizontais (FFT)")
        self.assertTrue(d.regional_panel.isHidden())
        self.assertFalse(d.fft_panel.isHidden())
        d.filter.setCurrentText(REGIONAL_FILTER)
        self.assertIsNone(d.regional_candidates.currentData())
        self.assertFalse(d.preview.isEnabled())

    def test_delayed_diagnosis_and_preview_are_rejected(self):
        d = self.dialog
        with patch.object(d,"_start") as worker:
            d._detect_regional()
            operation,callback = worker.call_args.args
        report = operation()
        d._invalidate_pending()
        callback(report)
        self.assertIsNone(d.regional_candidates.currentData())
        self.assertEqual(d.regional_candidates.count(),1)
        self.analyze()
        with patch.object(d,"_start") as worker:
            d._preview_regional()
            operation,callback = worker.call_args.args
        payload = operation()
        d._fields["strength_percent"].setValue(50)
        callback(payload)
        self.assertIsNone(d._session.pending)
        self.assertFalse(d.apply_button.isEnabled())

    def test_residual_comparison_preview_lifecycle(self):
        d = self.dialog
        self.analyze()
        d.regional_method.setCurrentIndex(d.regional_method.findData("residual"))
        self.assertFalse(d.regional_residual_compare.isEnabled())
        self.dispatch(d.regional_residual_analyze.click)
        with patch("archivia.gui_restoration.ResidualMapDialog.exec",
                   return_value=QDialog.DialogCode.Accepted):
            d.regional_residual_map.click()
        self.assertTrue(d.preview.isEnabled())
        self.dispatch(d.preview.click)
        self.assertTrue(d.regional_residual_compare.isEnabled())
        self.assertIs(d._session.current,self.source)
        before,after,report = d._regional_comparison
        self.assertIs(before,self.source)
        self.assertIs(after,d._session.pending[0])
        self.assertTrue(report["regions"])
        with patch("archivia.gui_restoration.ResidualComparisonDialog.exec",
                   return_value=QDialog.DialogCode.Accepted) as execute:
            d.regional_residual_compare.click()
            execute.assert_called_once()
        self.assertIs(d._session.current,self.source)
        d._fields["strength_percent"].setValue(50)
        self.assertIsNone(d._regional_comparison)
        self.assertFalse(d.regional_residual_compare.isEnabled())
        self.dispatch(d.preview.click)
        self.assertTrue(d.regional_residual_compare.isEnabled())
        d._apply()
        self.assertFalse(d.regional_residual_compare.isEnabled())
        self.assertIsNone(d._regional_comparison)

    def test_optional_second_pass_preserves_review_and_invalidates_preview(self):
        d = self.dialog
        self.analyze()
        d.regional_method.setCurrentIndex(d.regional_method.findData("residual"))
        self.assertFalse(d.regional_residual_refine.isChecked())
        self.dispatch(d.regional_residual_analyze.click)
        with patch("archivia.gui_restoration.ResidualMapDialog.exec",
                   return_value=QDialog.DialogCode.Accepted):
            d.regional_residual_map.click()
        d._fields["strength_percent"].setValue(50)
        self.dispatch(d.preview.click)
        self.assertFalse(d._session.pending[2]["refine_persistent"])
        cache = d._regional_residual_cache
        with patch.object(d,"_start") as worker:
            d.regional_residual_refine.setChecked(True)
            worker.assert_not_called()
        self.assertIsNone(d._session.pending)
        self.assertIsNone(d._regional_comparison)
        self.assertIs(d._regional_residual_cache,cache)
        self.assertTrue(d._regional_residual_reviewed)
        self.assertTrue(d.preview.isEnabled())
        self.assertFalse(d.apply_button.isEnabled())
        self.dispatch(d.preview.click)
        result,_,params = d._session.pending
        self.assertTrue(params["refine_persistent"])
        self.assertIn(params["refinement_status"],("accepted","no_targets",
            "no_changes","rejected_by_measurement","rejected_by_shift_limit"))
        self.assertIn("Segunda passagem:",d.preview_origin.text())
        self.assertTrue(all(type(v) in (int,float,str,bool) for v in params.values()))
        self.assertIs(d._session.current,self.source)
        self.assertTrue(d.regional_residual_compare.isEnabled())
        self.assertEqual(d._regional_comparison[2]["refinement"]["status"],
                         params["refinement_status"])
        d._apply()
        np.testing.assert_array_equal(d._session.current,result)
        self.assertTrue(d._session.history[-1][1]["refine_persistent"])

    def test_profile_full_review_preview_and_history(self):
        d = self.dialog
        self.analyze()
        d.regional_method.setCurrentIndex(d.regional_method.findData("profile_full"))
        self.assertFalse(d.regional_profile_panel.isHidden())
        self.assertFalse(d.preview.isEnabled())
        self.dispatch(d.regional_profile_analyze.click)
        with patch("archivia.gui_restoration.ProfileReviewDialog.exec",
                   return_value=QDialog.DialogCode.Rejected):
            d.regional_profile_review.click()
        self.assertFalse(d.preview.isEnabled())
        with patch("archivia.gui_restoration.ProfileReviewDialog.exec",
                   return_value=QDialog.DialogCode.Accepted):
            d.regional_profile_review.click()
        self.assertTrue(d.preview.isEnabled())
        self.dispatch(d.preview.click)
        result,_,params = d._session.pending
        self.assertEqual(params["band_method"],"profile_full")
        self.assertLess(params["profile_luma_after"],params["profile_luma_before"])
        self.assertIn("Perfil completo",d.preview_origin.text())
        self.assertIn("Completo",d.preview_origin.text())
        self.assertIn("Complementar",d.preview_origin.text())
        self.assertIn("pixels alterados",d.preview_origin.text())
        self.assertIn("profile_luma_remaining_after",params)
        self.assertIn("profile_luma_full_after",params)
        self.assertIs(d._session.current,self.source)
        np.testing.assert_array_equal(result[:,:,3],self.source[:,:,3])
        np.testing.assert_array_equal(result[self.source[:,:,3]==0],
                                      self.source[self.source[:,:,3]==0])
        self.assertTrue(all(type(v) in (int,float,str,bool) for v in params.values()))
        d._apply()
        self.assertIsNone(d._regional_profile_cache)
        self.assertFalse(d.preview.isEnabled())
        self.assertEqual(d._session.history[-1][1]["band_method"],"profile_full")

    def test_profile_shift_control_invalidates_preview_and_preserves_review(self):
        d = self.dialog
        self.analyze()
        d.regional_method.setCurrentIndex(d.regional_method.findData("profile_full"))
        self.assertEqual(d.regional_profile_max_shift.value(),8)
        self.assertEqual(d.regional_profile_max_shift.minimum(),2)
        self.assertEqual(d.regional_profile_max_shift.maximum(),16)
        self.dispatch(d.regional_profile_analyze.click)
        with patch("archivia.gui_restoration.ProfileReviewDialog.exec",
                   return_value=QDialog.DialogCode.Accepted):
            d.regional_profile_review.click()
        self.dispatch(d.preview.click)
        self.assertEqual(d._session.pending[2]["profile_max_shift"],8)
        cache = d._regional_profile_cache
        d.regional_profile_shift_slider.setValue(12)
        self.assertEqual(d.regional_profile_max_shift.value(),12)
        self.assertIsNone(d._session.pending)
        self.assertFalse(d.apply_button.isEnabled())
        self.assertIs(d._regional_profile_cache,cache)
        self.assertTrue(d._regional_profile_reviewed)
        self.dispatch(d.preview.click)
        params = d._session.pending[2]
        self.assertEqual(params["profile_max_shift"],12)
        self.assertLessEqual(params["max_applied_shift"],12)
        self.assertGreaterEqual(params["profile_shift_limited_pixels"],0)
        self.assertIn("Pixels limitados pelo teto",d.preview_origin.text())
        self.assertIs(d._session.current,self.source)
        d._reset_parameters()
        self.assertEqual(d.regional_profile_max_shift.value(),8)
        self.assertIsNone(d._session.pending)

    def test_profile_chart_renders_real_curve_pixels(self):
        from PySide6.QtGui import QColor
        from archivia.gui_restoration_band_profile import ProfileReviewDialog
        d = self.dialog
        self.analyze()
        d.regional_method.setCurrentIndex(d.regional_method.findData("profile_full"))
        self.dispatch(d.regional_profile_analyze.click)
        dialog = ProfileReviewDialog(d._regional_profile_cache[2],"full","luma",d)
        try:
            dialog.show()
            self.app.processEvents()
            pixmap = dialog.chart.pixmap()
            self.assertFalse(pixmap.isNull())
            image = dialog.chart.grab().toImage()
            colors = {QColor(c).rgb() for c in ("#63b9dd","#55bc94","#e6b65c")}
            found = set()
            for y in range(0,image.height(),2):
                for x in range(0,image.width(),2):
                    rgb = image.pixelColor(x,y).rgb()
                    if rgb in colors:
                        found.add(rgb)
            self.assertGreaterEqual(len(found),2)
            dialog.resize(900,560)
            self.app.processEvents()
            self.assertFalse(dialog.chart.pixmap().isNull())
        finally:
            dialog.close()
            dialog.deleteLater()

    def test_profile_review_invalidates_on_channel_and_method_change(self):
        d = self.dialog
        self.analyze()
        d.regional_method.setCurrentIndex(d.regional_method.findData("profile_full"))
        self.dispatch(d.regional_profile_analyze.click)
        with patch("archivia.gui_restoration.ProfileReviewDialog.exec",
                   return_value=QDialog.DialogCode.Accepted):
            d.regional_profile_review.click()
        self.assertTrue(d.preview.isEnabled())
        d.regional_profile_channel.setCurrentIndex(1)
        self.assertFalse(d.preview.isEnabled())
        self.assertFalse(d._regional_profile_reviewed)
        self.assertIsNotNone(d._regional_profile_cache)
        d.regional_method.setCurrentIndex(d.regional_method.findData("profile_remaining"))
        self.assertIsNone(d._regional_profile_cache)
        self.assertFalse(d.preview.isEnabled())

    def test_no_candidate_does_not_enable_preview(self):
        d = self.dialog
        d._loaded(np.full((360,192,3),120,dtype=np.uint8))
        d._update_history_buttons()
        self.dispatch(d.regional_detect.click)
        self.assertIn("Nenhum padrão",d.regional_info.text())
        self.assertEqual(d.regional_candidates.count(),1)
        self.assertFalse(d.preview.isEnabled())
        self.assertFalse(d.apply_button.isEnabled())

    def test_busy_worker_blocks_regional_actions(self):
        d = self.dialog
        self.analyze()
        d._worker = object()
        try:
            d._update_history_buttons()
            self.assertFalse(d.regional_detect.isEnabled())
            self.assertFalse(d.preview.isEnabled())
            with patch.object(d,"_start") as worker:
                d._detect_regional()
                d._preview_regional()
                worker.assert_not_called()
        finally:
            d._worker = None
            d._update_history_buttons()
