"""Exercise the local AI progress display through the editor and trace."""
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock, patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
try:
    from PySide6.QtWidgets import QApplication, QDialog
    from archivia.gui_restoration import RestorationDialog
    from archivia.restoration_ai_trace import AiRunTrace
except ImportError:
    QApplication = None


@unittest.skipIf(QApplication is None, "Optional GUI dependencies unavailable")
class AiProgressTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        with patch.object(RestorationDialog, "_start"):
            self.dialog = RestorationDialog(Path("."), Path("synthetic.png"), (0, 0))
        self.addCleanup(self.dispose_dialog)
        self.dialog._ai_trace = AiRunTrace(Path(folder.name) / "trace.jsonl")
        self.dialog._ai_factor = 4
        self.panel = self.dialog.ai_progress

    def dispose_dialog(self):
        self.dialog._ai_clock.stop()
        QDialog.reject(self.dialog)
        self.dialog.deleteLater()
        self.app.processEvents()

    def phase_states(self):
        return [label.property("phaseState") for label in self.panel.phase_labels]

    def test_trace_drives_activity_time_and_phase_without_percentage(self):
        dialog = self.dialog
        trace = dialog._ai_trace
        with patch("archivia.restoration_ai_trace.time.monotonic", return_value=trace._started + 113):
            trace.mark("load")
        with patch("archivia.restoration_ai_trace.time.monotonic", return_value=trace._started + 145):
            dialog._refresh_ai_trace()
        self.assertFalse(self.panel.isHidden())
        self.assertTrue(dialog.preview_origin.isHidden())
        self.assertEqual(self.panel.model.text(), "Kandinsky ImageSR 4x · BF16")
        self.assertIn("Carregando pesos", self.panel.activity.text())
        self.assertIn("00:02:25", self.panel.total.text())
        self.assertIn("00:00:32", self.panel.activity_time.text())
        self.assertEqual(self.phase_states(), ["complete", "current", "waiting", "waiting"])
        self.assertEqual(self.panel.activity_indicator.maximum(), 0)

        trace.mark("infer")
        dialog._ai_variant = "gguf"
        dialog._refresh_ai_trace()
        self.assertEqual(self.panel.model.text(), "Kandinsky ImageSR 4x · GGUF Q8_0")
        self.assertEqual(self.phase_states(), ["complete", "complete", "current", "waiting"])
        trace.mark("render")
        dialog._refresh_ai_trace()
        self.assertEqual(self.phase_states(), ["complete", "complete", "complete", "current"])
        trace.mark("done")
        dialog._refresh_ai_trace()
        self.assertTrue(self.panel.isHidden())
        self.assertFalse(dialog.preview_origin.isHidden())

    def test_cancel_hands_back_to_editor_status_and_next_run_starts_clean(self):
        dialog = self.dialog
        dialog._ai_runner = Mock()
        dialog._ai_trace.mark("infer")
        dialog._cancel_ai()
        self.assertIn("Cancelamento", self.panel.activity.text())
        dialog._worker_failed("JobCancelled: Processamento cancelado.")
        self.assertTrue(self.panel.isHidden())
        self.assertIn("cancelada", dialog.preview_origin.text())

        dialog._ai_model = "lama"
        dialog._ai_trace = AiRunTrace(dialog._ai_trace.path)
        dialog._refresh_ai_trace()
        self.assertEqual(self.panel.model.text(), "LaMa")
        self.assertEqual(self.phase_states(), ["current", "waiting", "waiting", "waiting"])
