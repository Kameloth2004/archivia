"""Janela de restauração, exportação de imagens e projetos."""
from __future__ import annotations

from pathlib import Path

from PySide6.QtCore import QThread, Signal, Qt, QTimer
from PySide6.QtGui import QImage, QImageReader, QPainter, QColor, QShortcut, QKeySequence
from PySide6.QtWidgets import (
    QDialog, QLabel, QPushButton, QVBoxLayout, QHBoxLayout, QFormLayout,
    QComboBox, QDoubleSpinBox, QWidget, QSplitter, QInputDialog, QSpinBox, QTabWidget, QFrame, QSlider,
)

from .gui_viewer import verified_file, PREVIEW_MAX_BYTES
from .gui_restoration_view import RestorationView
from .restoration_diagnostics import measured_period, preview_difference
from .restoration_band_diagnostics import diagnose_horizontal_bands
from .restoration_band_masks import propose_band_mask
from .restoration_band_hybrid import preview_band_hybrid
from .restoration_band_local import diagnose_local_band_residual
from .restoration_band_correct_local import preview_local_band_correction
from .restoration_band_profile import diagnose_periodic_profile
from .restoration_band_correct_profile import preview_periodic_profile_correction
from .gui_restoration_band_profile import ProfileReviewDialog, eligible_profiles
from .gui_restoration_band_map import ResidualMapDialog, ResidualComparisonDialog, cell_value
from . import restoration, restoration_detail
from .gui_restoration_charts import ChannelField, HistogramChart, CurveChart
from .gui_restoration_layout import DARK_STYLE, ToolNavigator, heading, scroll_page, slider_field
from .restoration_session import RestorationSession
from .restoration_preview import PreviewRequests
from .gui_restoration_ai_settings import RestorationAiOverview, RestorationAiSettings
from .gui_restoration_ai_progress import RestorationAiProgress
from .restoration_ai import AiJobRequest, ImageData, ModelRegistry, AiJobRunner
from .restoration_ai_preferences import KANDINSKY_VARIANTS, load_preference
from .restoration_ai_kandinsky_provider import KandinskyProvider
from .restoration_ai_blend import blend_ai_result
from .restoration_ai_lama_provider import LamaProvider
from .restoration_ai_lama_masks import prepare_mask, compose_inpainting
from .restoration_ai_harmonize import harmonize_local
from .restoration_ai_trace import AiRunTrace, TERMINAL, last_trace_path
from .restoration_ai import JobCancelled, MAX_OUTPUT_PIXELS
from .restoration_ai_upscale import prepare_upscale
from .restoration_clone import CloneStroke
from .restoration_project import save_project, load_project, project_digest, KEYS
from .restoration_mask_history import MaskHistory
from .restoration_export import export_restored_image, FORMATS
from .restoration_color_select import select_color, merge_selection
from .restoration_masks import edit_shape, edit_stroke, reference_overlay, prepare_reference_masks, preserve_protected

MAX_PIXELS = 8_000_000
REGIONAL_FILTER = "Linhas horizontais (regional)"


class PeakChart(QWidget):
    """Graph of detected peaks, not the full FFT spectrum."""
    def __init__(self, candidates, parent=None):
        super().__init__(parent)
        self.candidates = sorted(candidates, key=lambda item: item['period'])
        self.setMinimumSize(540, 280)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.fillRect(self.rect(), QColor('#ffffff'))
        painter.setPen(QColor('#13435b'))
        left, top, bottom = 46, 25, self.height() - 42
        width = self.width() - left - 20
        height = bottom - top
        peak = max((item['amplitude'] for item in self.candidates), default=1)
        painter.drawLine(left, top, left, bottom)
        painter.drawLine(left, bottom, left + width, bottom)
        for i in range(5):
            y = round(bottom - height * i / 4)
            painter.setPen(QColor('#13435b'))
            painter.drawText(3, y + 4, f'{peak*i/4:.1f}')
        count = max(len(self.candidates), 1)
        cell = width / count
        for i, item in enumerate(self.candidates):
            x = round(left + (i + .5) * cell)
            bar = max(1, round(height * item['amplitude'] / peak))
            painter.fillRect(x - 10, bottom - bar, 20, bar, QColor('#0799af'))
            painter.setPen(QColor('#13435b'))
            painter.drawText(x - 19, bottom + 15, f"{item['period']:.2f}")
        painter.drawText(left, self.height()-6, 'Período (px) — amplitude estimada (níveis de intensidade)')
        painter.end()


def load_restoration_image(root, path, expected):
    import numpy as np
    info = verified_file(root, path, expected)
    if info.st_size > PREVIEW_MAX_BYTES:
        raise ValueError("Arquivo acima de 80 MiB.")
    reader = QImageReader(str(path))
    reader.setAutoTransform(True)
    size = reader.size()
    if not size.isValid() or not 0 < size.width() * size.height() <= MAX_PIXELS:
        raise ValueError("Imagem inválida ou acima de 8 megapixels.")
    if reader.supportsAnimation() or reader.imageCount() > 1:
        raise ValueError("Somente imagens estáticas de uma página nesta etapa.")
    image = reader.read()
    if image.isNull():
        raise ValueError(reader.errorString())
    verified_file(root, path, expected)
    channels = 4 if image.hasAlphaChannel() else 3
    format_ = QImage.Format.Format_RGBA8888 if channels == 4 else QImage.Format.Format_RGB888
    image = image.convertToFormat(format_)
    return np.frombuffer(image.constBits(), dtype=np.uint8).reshape(
        image.height(), image.bytesPerLine()
    )[:, :image.width()*channels].reshape(image.height(), image.width(), channels).copy()


def array_to_image(array):
    import numpy as np
    array = np.ascontiguousarray(array)
    if array.dtype != np.uint8 or array.ndim != 3 or array.shape[2] not in (3, 4):
        raise ValueError("Expected uint8 RGB or RGBA array")
    height, width, channels = array.shape
    format_ = QImage.Format.Format_RGBA8888 if channels == 4 else QImage.Format.Format_RGB888
    return QImage(array.data, width, height, width * channels, format_).copy()


def apply_preview_filter(source, function, params):
    """Keep alpha and fully transparent RGB intact; motor remains RGB-only."""
    import numpy as np
    if source.shape[2] == 3:
        return function(source, **params)
    rgb = np.ascontiguousarray(source[:, :, :3])
    adjusted = function(rgb, **params)
    result = source.copy()
    visible = source[:, :, 3] > 0
    result[:, :, :3][visible] = adjusted[visible]
    return result


# labels, function name, parameter bounds/default/step.
FILTERS = {
    "Linhas horizontais (FFT)": ("reduce_horizontal_bands", (
        ("period", "Período (px)", 2.01, 128, 12, 0.01),
        ("harmonics", "Harmônicas", 1, 8, 1, 1),
        ("bandwidth", "Largura de banda (bins FFT)", 0.5, 2, 1, 0.1),
        ("strength", "Intensidade", 0, 1, 0.75, 0.05),
    )),
    "Linhas horizontais (adaptativo)": ("reduce_residual_bands", (
        ("radius", "Raio vertical (px)", 2, 32, 4, 1),
        ("threshold", "Limiar", 0, 100, 4, 1),
        ("strength", "Intensidade", 0, 1, 0.75, 0.05),
        ("max_shift", "Correção máxima", 1, 100, 30, 1),
    )),
    "Interpolação de linhas": ("interpolate_horizontal_damage", (
        ("max_width", "Largura máxima (px)", 1, 12, 4, 1),
        ("strength", "Intensidade", 0, 1, 1, 0.05),
    )),
    "Poeira e partículas": ("repair_masked_pixels", (
        ("radius", "Raio de reconstrução", 1, 10, 3, 1),
    )),
    "Riscos e arranhões": ("repair_masked_pixels", (
        ("radius", "Raio de reconstrução", 1, 10, 3, 1),
    )),
    "Manchas cromáticas": ("correct_masked_stain", (
        ("strength", "Intensidade", 0, 1, 0.5, 0.05),
        ("max_shift", "Correção cromática máxima", 1, 80, 40, 1),
    )),
    "Equilíbrio de branco": ("white_balance_reference", (
        ("strength", "Intensidade", 0, 1, 0.5, 0.05),
    )),
    "Cores": ("adjust_color", (
        ("temperature", "Temperatura", -1, 1, 0, 0.05),
        ("tint", "Verde / magenta", -1, 1, 0, 0.05),
        ("saturation", "Saturação", 0, 2, 1, 0.05),
        ("hue", "Rotação de tonalidade", -180, 180, 0, 1),
    )),
    "Ajustes tonais": ("adjust_tone", (
        ("brightness", "Luminosidade", -1, 1, 0, 0.05),
        ("contrast", "Contraste", 0.5, 2, 1, 0.05),
        ("exposure", "Exposição (EV)", -3, 3, 0, 0.1),
        ("gamma", "Gama", 0.25, 4, 1, 0.05),
        ("shadows", "Sombras", -1, 1, 0, 0.05),
        ("highlights", "Realces", -1, 1, 0, 0.05),
    )),
    "Níveis RGB": ("adjust_levels", (
        ("channel", "Canal", 0, 3, 0, 1),
        ("black", "Entrada — preto", 0, 254, 0, 1),
        ("white", "Entrada — branco", 1, 255, 255, 1),
        ("gamma", "Gama (meios-tons)", 0.1, 5, 1, 0.05),
        ("output_black", "Saída — preto", 0, 254, 0, 1),
        ("output_white", "Saída — branco", 1, 255, 255, 1),
    )),
    "Curvas RGB": ("adjust_curves", (
        ("channel", "Canal", 0, 3, 0, 1),
        ("black", "Preto (0)", 0, 255, 0, 1),
        ("shadows", "Sombras (64)", 0, 255, 64, 1),
        ("midtones", "Meios-tons (128)", 0, 255, 128, 1),
        ("highlights", "Realces (192)", 0, 255, 192, 1),
        ("white", "Branco (255)", 0, 255, 255, 1),
    )),
    "Nitidez seletiva": ("sharpen_detail", (
        ("amount", "Intensidade", 0, 2, 0.5, 0.05),
        ("radius", "Raio (px)", 0.3, 5, 1, 0.1),
        ("threshold", "Limiar", 0, 50, 4, 1),
    )),
    "Contraste local (CLAHE)": ("local_contrast", (
        ("strength", "Intensidade", 0, 1, 0.35, 0.05),
        ("clip_limit", "Limite de contraste", 1, 8, 2, 0.1),
        ("tiles", "Divisões por eixo", 2, 16, 8, 1),
    )),
    "Desfoque seletivo": ("selective_blur", (
        ("strength", "Intensidade", 0, 1, 0.5, 0.05),
        ("radius", "Raio (px)", 0.3, 15, 1.5, 0.1),
    )),
    "Iluminação desigual": ("correct_uneven_lighting", (
        ("strength", "Intensidade", 0, 1, 0.5, 0.05),
        ("scale", "Escala (% do menor lado)", 5, 50, 15, 1),
        ("max_shift", "Correção máxima", 1, 80, 30, 1),
    )),
    "Redução de granulação": ("reduce_grain", (
        ("strength", "Intensidade", 0, 1, 0.5, 0.05),
        ("radius", "Raio (px)", 1, 7, 3, 1),
        ("sensitivity", "Sensibilidade tonal", 1, 50, 12, 1),
    )),
    "Correção de desfoque": ("correct_blur", (
        ("strength", "Intensidade", 0, 1, 0.5, 0.05),
        ("radius", "Raio gaussiano (px)", 0.3, 3, 1.2, 0.1),
        ("iterations", "Iterações", 1, 12, 5, 1),
        ("max_shift", "Correção máxima", 1, 60, 25, 1),
    )),
    "Conversão monocromática": ("convert_monochrome", (
        ("strength", "Intensidade", 0, 1, 1, 0.05),
        ("red", "Peso vermelho", 0, 100, 30, 1),
        ("green", "Peso verde", 0, 100, 59, 1),
        ("blue", "Peso azul", 0, 100, 11, 1),
    )),
    REGIONAL_FILTER: ("preview_horizontal_bands", (
        ("strength_percent", "Intensidade (%)", 0, 100, 75, 5),
    )),
    "Redução de ruído": ("reduce_noise", (
        ("strength", "Intensidade", 0, 1, 0.35, 0.05),
        ("luminance", "Luminância", 0, 20, 6, 1),
        ("chroma", "Cromaticidade", 0, 20, 8, 1),
        ("preserve_detail", "Preservar detalhes", 0, 1, 0.75, 0.05),
    )),
}


DAMAGE_FILTERS = {"Interpolação de linhas", "Poeira e partículas", "Riscos e arranhões"}
REFERENCE_FILTERS = {"Manchas cromáticas", "Equilíbrio de branco"}
OPTIONAL_MASK_FILTERS = {"Nitidez seletiva", "Contraste local (CLAHE)", "Desfoque seletivo", "Iluminação desigual", "Redução de granulação", "Correção de desfoque", "Conversão monocromática"}
MASK_FILTERS = DAMAGE_FILTERS | REFERENCE_FILTERS | OPTIONAL_MASK_FILTERS


class _RestorationWorker(QThread):
    ready = Signal(object)
    failed = Signal(str)

    def __init__(self, operation, parent=None):
        super().__init__(parent)
        self.operation = operation

    def run(self):
        try:
            self.ready.emit(self.operation())
        except Exception as exc:
            self.failed.emit(f"{type(exc).__name__}: {str(exc)[:250]}")


class RestorationDialog(QDialog):
    def __init__(self, root, path, expected, parent=None):
        super().__init__(parent)
        self.setWindowTitle("ArchivIA — Restauração fotográfica")
        self.setWindowFlags(self.windowFlags() | Qt.WindowType.WindowMinMaxButtonsHint)
        self.resize(1440, 820)
        self.setMinimumSize(960, 580)
        self.setStyleSheet(DARK_STYLE)
        self._source = None
        self._source_path = Path(path)
        self._saved_digest = None
        self._saved_project_digest = None
        self._session = None
        self._mask = None
        self._reference = None
        self._protection = None
        self._mask_histories = {key: MaskHistory() for key in ('_mask', '_reference', '_protection')}
        self._stroke_target = None
        self._clone_stroke = None
        self._clone_preview_timer = QTimer(self)
        self._clone_preview_timer.setSingleShot(True)
        self._clone_preview_timer.setInterval(33)
        self._clone_preview_timer.timeout.connect(self._render_clone_preview)
        self._worker = None
        self._live_worker = False
        self._ai_runner = None
        self._ai_cache = None
        self._ai_trace = None
        self._ai_factor = 1
        self._ai_variant = "bf16"
        self._ai_model = 'kandinsky-imagesr'
        self._upscale_result = None
        self._ai_cancel_requested = False
        self._ai_clock = QTimer(self)
        self._ai_clock.setInterval(500)
        self._ai_clock.timeout.connect(self._refresh_ai_trace)
        self._preview_stale = False
        self._preview_requests = PreviewRequests()
        self._preview_timer = QTimer(self)
        self._preview_timer.setSingleShot(True)
        self._preview_timer.setInterval(300)
        self._preview_timer.timeout.connect(self._run_live_preview)
        self._fields = {}
        self._field_sliders = {}
        self._syncing = False
        self._measure_points = []
        self._peak_data = []
        self._sync_timer = QTimer(self)
        self._sync_timer.setSingleShot(True)
        self._sync_timer.timeout.connect(self._sync_pending)
        self._sync_source = None
        outer = QVBoxLayout(self)
        outer.setContentsMargins(10,8,10,8)
        outer.setSpacing(8)
        header = QHBoxLayout()
        header.addWidget(heading("ArchivIA  /  Restauração", "heading"))
        self.file_title = QLabel(path.name)
        self.file_title.setTextFormat(Qt.TextFormat.PlainText)
        self.file_title.setProperty('role','muted')
        from PySide6.QtWidgets import QSizePolicy
        self.file_title.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Preferred)
        self.file_title.setToolTip(path.name)
        header.addWidget(self.file_title,1)
        project_row = QHBoxLayout()
        self.project_open = QPushButton('Abrir projeto...')
        self.project_save = QPushButton('Salvar projeto como...')
        self.project_open.clicked.connect(self._open_project)
        self.project_save.clicked.connect(self._save_project)
        project_row.addWidget(self.project_open)
        project_row.addWidget(self.project_save)
        header.addLayout(project_row)
        outer.addLayout(header)
        workspace = QSplitter(Qt.Orientation.Horizontal)
        workspace.setChildrenCollapsible(False)
        sidebar = QWidget()
        sidebar.setObjectName("restorationSidebar")
        sidebar.setMinimumWidth(195)
        sidebar.setMaximumWidth(330)
        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(8,10,8,8)
        sidebar_layout.addWidget(heading("FERRAMENTAS"))
        self.navigator = ToolNavigator()
        sidebar_layout.addWidget(self.navigator,1)
        sidebar_layout.addWidget(heading("INTELIGÊNCIA ARTIFICIAL"))
        self.ai_overview_button = QPushButton("IA local — modelos")
        self.ai_overview_button.setToolTip("Consultar disponibilidade dos modelos configurados")
        self.ai_overview_button.clicked.connect(self._open_ai_overview)
        sidebar_layout.addWidget(self.ai_overview_button)
        self.ai_cancel_button = QPushButton('Cancelar IA')
        self.ai_cancel_button.clicked.connect(self._cancel_ai)
        self.ai_cancel_button.hide()
        sidebar_layout.addWidget(self.ai_cancel_button)
        workspace.addWidget(sidebar)
        canvas = QWidget()
        canvas.setObjectName("restorationCanvas")
        canvas_layout = QVBoxLayout(canvas)
        canvas_layout.setContentsMargins(6,6,6,6)
        canvas_layout.setSpacing(5)
        split = QSplitter(Qt.Orientation.Horizontal)
        self.before, self.after = RestorationView(), RestorationView()
        self.before.view_changed.connect(lambda: self._queue_sync(self.before))
        self.after.view_changed.connect(lambda: self._queue_sync(self.after))
        self.before.point_selected.connect(self._measure_point)
        self.after.mask_point.connect(self._edit_mask_point)
        self.after.mask_segment.connect(self._edit_mask_segment)
        self.after.mask_shape.connect(self._edit_mask_shape)
        self.after.color_sample.connect(self._edit_color_sample)
        self.after.stroke_finished.connect(self._finish_mask_stroke)
        self.after.clone_source_selected.connect(self._select_clone_source)
        for label, view in (("Original", self.before), ("Prévia", self.after)):
            panel = QWidget()
            layout = QVBoxLayout(panel)
            layout.setContentsMargins(0,0,0,0)
            layout.setSpacing(4)
            layout.addWidget(heading(label.upper()))
            layout.addWidget(view, 1)
            split.addWidget(panel)
        self.preview_origin = QLabel("Sem prévia ativa")
        self.preview_origin.setTextFormat(Qt.TextFormat.PlainText)
        self.preview_origin.setWordWrap(True)
        self.preview_origin.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
        self.preview_origin.setMinimumWidth(0)
        from PySide6.QtWidgets import QSizePolicy
        self.preview_origin.setSizePolicy(QSizePolicy.Policy.Ignored,QSizePolicy.Policy.Minimum)
        self.preview_origin.setStyleSheet("QLabel { color: #e5f2f7; background: #174654; border: 1px solid #41b6ca; padding: 6px; font-weight: bold; }")
        canvas_layout.addWidget(self.preview_origin)
        self.ai_progress = RestorationAiProgress()
        self.ai_progress.hide()
        canvas_layout.addWidget(self.ai_progress)
        self.ai_intensity_panel = QWidget()
        intensity_row = QHBoxLayout(self.ai_intensity_panel)
        intensity_row.setContentsMargins(4, 0, 4, 0)
        intensity_row.addWidget(QLabel("Intensidade IA"))
        self.ai_intensity_slider = QSlider(Qt.Orientation.Horizontal)
        self.ai_intensity_slider.setRange(0, 100)
        self.ai_intensity_slider.setValue(100)
        self.ai_intensity_slider.setTracking(False)
        self.ai_intensity_slider.setToolTip("Mistura a saída neural com a entrada; não executa novamente o modelo.")
        intensity_row.addWidget(self.ai_intensity_slider, 1)
        self.ai_intensity_value = QSpinBox()
        self.ai_intensity_value.setRange(0, 100)
        self.ai_intensity_value.setSuffix("%")
        self.ai_intensity_value.setValue(100)
        self.ai_intensity_value.setKeyboardTracking(False)
        intensity_row.addWidget(self.ai_intensity_value)
        self.ai_intensity_slider.valueChanged.connect(self._change_ai_intensity)
        self.ai_intensity_value.valueChanged.connect(self._change_ai_intensity)
        canvas_layout.addWidget(self.ai_intensity_panel)
        self.ai_intensity_panel.hide()
        self.harmony_panel = QWidget()
        harmony_row = QHBoxLayout(self.harmony_panel)
        harmony_row.setContentsMargins(4,0,4,0)
        from PySide6.QtWidgets import QCheckBox
        self.harmony_enabled = QCheckBox("Harmonização local")
        self.harmony_enabled.setChecked(False)
        harmony_row.addWidget(self.harmony_enabled)
        self.harmony_strength = QSpinBox()
        self.harmony_strength.setRange(0,100)
        self.harmony_strength.setValue(80)
        self.harmony_strength.setSuffix("%")
        self.harmony_strength.setKeyboardTracking(False)
        harmony_row.addWidget(self.harmony_strength)
        self.harmony_radius = QSpinBox()
        self.harmony_radius.setRange(1,32)
        self.harmony_radius.setValue(8)
        self.harmony_radius.setSuffix(" px")
        self.harmony_radius.setKeyboardTracking(False)
        harmony_row.addWidget(QLabel("Referência"))
        harmony_row.addWidget(self.harmony_radius)
        self.harmony_luminosity = QCheckBox("Luminosidade")
        self.harmony_luminosity.setChecked(True)
        self.harmony_chroma = QCheckBox("Cor")
        self.harmony_chroma.setChecked(True)
        harmony_row.addWidget(self.harmony_luminosity)
        harmony_row.addWidget(self.harmony_chroma)
        self.harmony_apply = QPushButton("Atualizar harmonização")
        self.harmony_apply.clicked.connect(self._refresh_harmony)
        harmony_row.addWidget(self.harmony_apply)
        harmony_row.addStretch(1)
        canvas_layout.addWidget(self.harmony_panel)
        self.harmony_panel.hide()
        self._harmony_cache = None
        self._harmony_reference_excluded = None
        canvas_layout.addWidget(split, 1)
        zoom = QHBoxLayout()
        for label, method in (("Ajustar à tela", "fit_image"), ("1:1", "actual_size")):
            button = QPushButton(label)
            button.clicked.connect(lambda checked=False, m=method: self._zoom(m))
            zoom.addWidget(button)
        self.coordinates = QLabel("X: —  Y: —")
        self.before.position_changed.connect(self.coordinates.setText)
        self.after.position_changed.connect(self.coordinates.setText)
        self.zoom_label = QLabel('—%')
        self.after.zoom_changed.connect(lambda value: self.zoom_label.setText(f'{value}%'))
        zoom.addWidget(self.zoom_label)
        zoom.addStretch()
        self.clone_show_area = QCheckBox("Ver traçado")
        self.clone_show_area.setToolTip("Exibe uma marca ciano na prévia para localizar os pixels do último retoque.")
        self.clone_show_area.toggled.connect(self._refresh_clone_highlight)
        self.clone_show_area.hide()
        zoom.addWidget(self.clone_show_area)
        self.histogram_button = QPushButton("Histograma")
        self.histogram_button.clicked.connect(self._histograms)
        zoom.addWidget(self.histogram_button)
        self.fullscreen_button = QPushButton("Tela cheia")
        self.fullscreen_button.setToolTip("F11 — alternar tela cheia")
        self.fullscreen_button.clicked.connect(self._toggle_fullscreen)
        zoom.addWidget(self.fullscreen_button)
        self._fullscreen_shortcut = QShortcut(QKeySequence("F11"), self)
        self._fullscreen_shortcut.activated.connect(self._toggle_fullscreen)
        canvas_layout.addLayout(zoom)
        workspace.addWidget(canvas)
        inspector = QWidget()
        inspector.setObjectName("restorationInspector")
        inspector.setMinimumWidth(280)
        inspector.setMaximumWidth(460)
        inspector_layout = QVBoxLayout(inspector)
        inspector_layout.setContentsMargins(8,10,8,8)
        inspector_layout.setSpacing(8)
        inspector_layout.addWidget(heading("AJUSTES"))
        self.tool_heading = heading("", "heading")
        self.tool_heading.setWordWrap(True)
        inspector_layout.addWidget(self.tool_heading)
        self.inspector_tabs = QTabWidget()
        params_area, params_layout = scroll_page()
        mask_area, mask_page = scroll_page()
        self.inspector_tabs.addTab(params_area,"Parâmetros")
        self.inspector_tabs.addTab(mask_area,"Máscaras")
        inspector_layout.addWidget(self.inspector_tabs,1)
        workspace.addWidget(inspector)
        workspace.setStretchFactor(0,0)
        workspace.setStretchFactor(1,1)
        workspace.setStretchFactor(2,0)
        workspace.setSizes([225,850,335])
        outer.addWidget(workspace,1)
        self.filter = QComboBox(self)
        self.filter.addItems(FILTERS)
        self.filter.addItem("Pincel de clonagem")
        self.filter.hide()
        self.navigator.selected.connect(self.filter.setCurrentText)
        self.navigator.select_tool(self.filter.currentText())
        self.fft_panel = QWidget()
        diagnostic_row = QVBoxLayout(self.fft_panel)
        diagnostic_row.setContentsMargins(0, 0, 0, 0)
        self.measure = QPushButton("Medir período")
        self.measure.clicked.connect(self._begin_measure)
        self.detect = QPushButton("Detectar frequências")
        self.detect.clicked.connect(self._detect)
        self.candidates = QComboBox()
        self.candidates.addItem("Períodos detectados…", None)
        self.candidates.currentIndexChanged.connect(self._select_candidate)
        self.graph = QPushButton("Gráfico de picos")
        self.graph.setEnabled(False)
        self.graph.clicked.connect(self._show_graph)
        for widget in (self.measure, self.detect, self.candidates, self.graph):
            diagnostic_row.addWidget(widget)
        params_layout.addWidget(self.fft_panel)
        self.regional_panel = QWidget()
        regional_row = QVBoxLayout(self.regional_panel)
        regional_row.setContentsMargins(0,0,0,0)
        self.regional_detect = QPushButton("Detectar padrão automaticamente")
        self.regional_detect.clicked.connect(self._detect_regional)
        self.regional_info = QLabel("Analise a imagem atual para identificar linhas periódicas.")
        self.regional_info.setWordWrap(True)
        self.regional_candidates = QComboBox()
        self.regional_candidates.addItem("Selecione um padrão…",None)
        self.regional_candidates.currentIndexChanged.connect(self._regional_selection_changed)
        self.regional_details = QLabel("")
        self.regional_details.setWordWrap(True)
        for widget in (self.regional_detect,self.regional_info,self.regional_candidates,self.regional_details):
            regional_row.addWidget(widget)
        self.regional_method = QComboBox()
        self.regional_method.addItem("Atenuação regional", "spectral")
        self.regional_method.addItem("Reconstrução contextual", "contextual")
        self.regional_method.addItem("Híbrido", "hybrid")
        self.regional_method.addItem("Refinamento residual", "residual")
        self.regional_method.addItem("Perfil periódico complementar", "profile_remaining")
        self.regional_method.addItem("Perfil periódico completo", "profile_full")
        regional_row.addWidget(QLabel("Método de tratamento"))
        regional_row.addWidget(self.regional_method)
        self.regional_context_panel = QWidget()
        context_layout = QVBoxLayout(self.regional_context_panel)
        context_layout.setContentsMargins(0,0,0,0)
        self.regional_mask_button = QPushButton("Gerar máscara das linhas")
        self.regional_mask_button.clicked.connect(self._generate_regional_mask)
        self.regional_mask_info = QLabel("Gere e revise a máscara antes da prévia.")
        self.regional_mask_info.setWordWrap(True)
        context_layout.addWidget(self.regional_mask_button)
        context_layout.addWidget(self.regional_mask_info)
        self.regional_advanced = QPushButton("Parâmetros avançados")
        self.regional_advanced.setCheckable(True)
        context_layout.addWidget(self.regional_advanced)
        self.regional_advanced_panel = QWidget()
        advanced = QFormLayout(self.regional_advanced_panel)
        advanced.setContentsMargins(0,0,0,0)
        self.regional_width = QSpinBox()
        self.regional_width.setRange(0,12)
        self.regional_width.setSpecialValueText("Automática")
        self.regional_width.setSuffix(" px")
        self.regional_margin = QSpinBox()
        self.regional_margin.setRange(0,3)
        self.regional_margin.setSuffix(" px")
        self.regional_mix = QSpinBox()
        self.regional_mix.setRange(0,100)
        self.regional_mix.setValue(70)
        self.regional_mix.setSuffix(" %")
        self.regional_direction = QComboBox()
        self.regional_direction.addItem("Adaptativa","adaptive")
        self.regional_direction.addItem("Vertical","vertical")
        advanced.addRow("Largura da faixa",self.regional_width)
        advanced.addRow("Margem por lado",self.regional_margin)
        advanced.addRow("Reconstrução no híbrido",self.regional_mix)
        advanced.addRow("Direção",self.regional_direction)
        context_layout.addWidget(self.regional_advanced_panel)
        self.regional_advanced_panel.hide()
        self.regional_advanced.toggled.connect(self.regional_advanced_panel.setVisible)
        self.regional_context_panel.hide()
        regional_row.addWidget(self.regional_context_panel)
        self.regional_residual_panel = QWidget()
        residual_layout = QVBoxLayout(self.regional_residual_panel)
        residual_layout.setContentsMargins(0,0,0,0)
        self.regional_residual_analyze = QPushButton("Analisar resíduos locais")
        self.regional_residual_analyze.clicked.connect(self._analyze_regional_residual)
        self.regional_residual_map = QPushButton("Revisar mapa residual")
        self.regional_residual_map.clicked.connect(self._review_regional_residual)
        self.regional_residual_compare = QPushButton("Comparar resíduos da prévia")
        self.regional_residual_compare.clicked.connect(self._compare_regional_residual)
        self.regional_residual_compare.setEnabled(False)
        self.regional_residual_info = QLabel("Analise e revise o mapa antes da prévia.")
        self.regional_residual_info.setWordWrap(True)
        self.regional_residual_channel = QComboBox()
        self.regional_residual_channel.addItem("Luminosidade e cor","both")
        self.regional_residual_channel.addItem("Somente luminosidade","luma")
        self.regional_residual_channel.addItem("Somente cor","chroma")
        self.regional_residual_channel.currentIndexChanged.connect(self._residual_channel_changed)
        self.regional_residual_refine = QCheckBox("Segunda passagem seletiva")
        self.regional_residual_refine.setChecked(False)
        self.regional_residual_refine.setToolTip("Testa uma correção adicional conservadora apenas nos resíduos persistentes. O motor pode rejeitá-la.")
        self.regional_residual_refine.toggled.connect(self._parameter_changed)
        for widget in (self.regional_residual_analyze,self.regional_residual_map,
                       self.regional_residual_compare,self.regional_residual_info,QLabel("Componentes a corrigir"),
                       self.regional_residual_channel,self.regional_residual_refine):
            residual_layout.addWidget(widget)
        self.regional_residual_panel.hide()
        regional_row.addWidget(self.regional_residual_panel)
        self.regional_profile_panel = QWidget()
        profile_layout = QVBoxLayout(self.regional_profile_panel)
        profile_layout.setContentsMargins(0,0,0,0)
        self.regional_profile_analyze = QPushButton("Analisar perfil periódico")
        self.regional_profile_analyze.clicked.connect(self._analyze_regional_profile)
        self.regional_profile_review = QPushButton("Revisar perfil periódico")
        self.regional_profile_review.clicked.connect(self._review_regional_profile)
        self.regional_profile_channel = QComboBox()
        for label,key in (("Luminosidade e cor","both"),("Somente luminosidade","luma"),("Somente cor","chroma")):
            self.regional_profile_channel.addItem(label,key)
        self.regional_profile_channel.currentIndexChanged.connect(self._profile_channel_changed)
        self.regional_profile_info = QLabel("Analise e revise o perfil antes da prévia.")
        self.regional_profile_info.setWordWrap(True)
        for widget in (self.regional_profile_analyze,self.regional_profile_review,
                       self.regional_profile_info,QLabel("Componentes a corrigir"),self.regional_profile_channel):
            profile_layout.addWidget(widget)
        self.regional_profile_max_shift = QSpinBox()
        self.regional_profile_max_shift.setRange(2,16)
        self.regional_profile_max_shift.setValue(8)
        self.regional_profile_max_shift.setSuffix(" níveis")
        self.regional_profile_max_shift.setToolTip("Limite de alteração por canal RGB. Aumentar o limite não força uma correção maior.")
        self.regional_profile_max_shift.valueChanged.connect(self._parameter_changed)
        shift_control,self.regional_profile_shift_slider = slider_field("Limite máximo de deslocamento",self.regional_profile_max_shift)
        profile_layout.addWidget(shift_control)
        self.regional_profile_panel.hide()
        regional_row.addWidget(self.regional_profile_panel)
        self._regional_profile_cache = None
        self._regional_profile_reviewed = False
        params_layout.addWidget(self.regional_panel)
        self._regional_residual_cache = None
        self._regional_residual_reviewed = False
        self._regional_comparison = None
        self._regional_data = []
        self._regional_mask_cache = None
        self.regional_method.currentIndexChanged.connect(self._regional_method_changed)
        self.regional_width.valueChanged.connect(self._regional_geometry_changed)
        self.regional_margin.valueChanged.connect(self._regional_geometry_changed)
        self.regional_mix.valueChanged.connect(self._parameter_changed)
        self.regional_direction.currentIndexChanged.connect(self._parameter_changed)
        self.mask_panel = QWidget()
        mask_layout = QVBoxLayout(self.mask_panel)
        mask_layout.setContentsMargins(0, 0, 0, 0)
        self.mask_detect = QPushButton("Detectar danos")
        self.mask_detect.clicked.connect(self._detect_mask)
        self.mask_mode = QComboBox()
        self.mask_mode.addItems(["Navegar", "Marcar", "Apagar", "Marcar linha inteira", "Apagar linha inteira"])
        self.mask_mode.currentIndexChanged.connect(self._damage_mode_changed)
        self.mask_shape = self._make_shape_selector()
        self.brush_width = QSpinBox()
        self.brush_width.setRange(1, 99)
        self.brush_width.setValue(3)
        self.brush_width.valueChanged.connect(self._mask_mode_changed)
        self.mask_target = QComboBox()
        self.mask_target.addItems(["Tratamento (vermelho)", "Referência (ciano)"])
        self.mask_target.currentIndexChanged.connect(self._reference_target_changed)
        self.mask_threshold = QSpinBox()
        self.mask_threshold.setRange(1,255)
        self.mask_threshold.setValue(35)
        self.mask_clear = QPushButton("Limpar máscara")
        self.mask_clear.clicked.connect(self._clear_mask_undoable)
        self.mask_count = QLabel("0%")
        self.mask_count.setWordWrap(True)
        mask_layout.addWidget(heading("Seleção de tratamento"))
        self.brush_control, self.brush_slider = slider_field("Diâmetro (px)", self.brush_width)
        self.threshold_control, self.threshold_slider = slider_field("Limiar de detecção", self.mask_threshold)
        for widget in (self.mask_mode, self.mask_shape, self.brush_control, self.threshold_control,
                       self.mask_detect, self.mask_target, self.mask_clear, self.mask_count):
            mask_layout.addWidget(widget)
        mask_page.addWidget(self.mask_panel)
        self.protection_panel = QWidget()
        protection_row = QVBoxLayout(self.protection_panel)
        protection_row.setContentsMargins(0,0,0,0)
        self.protect_mode = QComboBox()
        self.protect_mode.addItems(["Proteção: desligar edição", "Proteger (verde)", "Apagar proteção"])
        self.protect_mode.currentIndexChanged.connect(self._protection_mode_changed)
        self.protect_shape = self._make_shape_selector()
        self.protect_width = QSpinBox()
        self.protect_width.setRange(1,99)
        self.protect_width.setValue(20)
        self.protect_width.valueChanged.connect(self._mask_mode_changed)
        self.protect_clear = QPushButton("Limpar proteção")
        self.protect_clear.clicked.connect(self._clear_protection)
        self.protect_show = QPushButton("Exibir proteção")
        self.protect_show.setCheckable(True)
        self.protect_show.setChecked(True)
        self.protect_show.toggled.connect(self._render_mask)
        self.protect_count = QLabel("Protegido: 0%")
        protection_row.addWidget(heading("Proteção de regiões"))
        protect_control, self.protect_slider = slider_field("Diâmetro (px)",self.protect_width)
        for widget in (self.protect_mode, self.protect_shape, protect_control, self.protect_show,
                       self.protect_clear, self.protect_count):
            protection_row.addWidget(widget)
        mask_page.addWidget(self.protection_panel)
        self.color_panel = QWidget()
        color_layout = QVBoxLayout(self.color_panel)
        color_layout.setContentsMargins(0,0,0,0)
        color_layout.addWidget(heading('Seleção por cor'))
        self.color_tolerance = QSpinBox()
        self.color_tolerance.setRange(0,255)
        self.color_tolerance.setValue(24)
        tolerance_control, _ = slider_field('Tolerância RGB',self.color_tolerance)
        color_layout.addWidget(tolerance_control)
        self.color_radius = QSpinBox()
        self.color_radius.setRange(1,512)
        self.color_radius.setValue(64)
        radius_control, _ = slider_field('Raio de busca (px)',self.color_radius)
        color_layout.addWidget(radius_control)
        self.color_connected = QComboBox()
        self.color_connected.addItem('Somente pixels conectados',True)
        self.color_connected.addItem('Pixels semelhantes no raio',False)
        color_layout.addWidget(self.color_connected)
        self.color_info = QLabel('Clique em um pixel na prévia. Cada clique altera apenas a máscara. Para ajustar, desfaça a seleção e clique novamente.')
        self.color_info.setWordWrap(True)
        color_layout.addWidget(self.color_info)
        mask_page.addWidget(self.color_panel)
        self.color_panel.hide()
        self.clone_panel = QWidget()
        clone_row = QVBoxLayout(self.clone_panel)
        clone_row.setContentsMargins(0,0,0,0)
        self.clone_pick_source = QPushButton("Selecionar origem")
        self.clone_pick_source.setCheckable(True)
        self.clone_pick_source.setToolTip("Na prévia, use o botão direito ou Alt + clique para selecionar a origem.")
        self.clone_pick_source.toggled.connect(self._pick_clone_source)
        self.clone_width = QSpinBox()
        self.clone_width.setRange(1,99)
        self.clone_width.setValue(20)
        self.clone_width.valueChanged.connect(self._mask_mode_changed)
        self.clone_opacity = QDoubleSpinBox()
        self.clone_hardness = QDoubleSpinBox()
        for field, value in ((self.clone_opacity,1.0),(self.clone_hardness,.75)):
            field.setRange(0,1)
            field.setSingleStep(.05)
            field.setValue(value)
        self.clone_hint = QLabel()
        self.clone_hint.setWordWrap(True)
        clone_row.addWidget(self.clone_pick_source)
        clone_row.addWidget(self.clone_hint)
        for label, field in (("Diâmetro (px)",self.clone_width),("Opacidade",self.clone_opacity),("Dureza",self.clone_hardness)):
            control, _ = slider_field(label,field)
            clone_row.addWidget(control)
        params_layout.addWidget(self.clone_panel)
        mask_history_row = QVBoxLayout()
        mask_history_row.addWidget(heading('Histórico de máscaras'))
        self.mask_history_target = QComboBox()
        self.mask_history_target.addItems(["Histórico: tratamento", "Histórico: referência", "Histórico: proteção"])
        self.mask_history_target.currentIndexChanged.connect(self._update_mask_history_buttons)
        self.mask_undo = QPushButton("Desfazer máscara")
        self.mask_undo.setToolTip("Ctrl+Z")
        self.mask_redo = QPushButton("Refazer máscara")
        self.mask_redo.setToolTip("Ctrl+Y")
        self.mask_undo.clicked.connect(lambda: self._navigate_mask_history(False))
        self.mask_redo.clicked.connect(lambda: self._navigate_mask_history(True))
        for widget in (self.mask_history_target, self.mask_undo, self.mask_redo):
            mask_history_row.addWidget(widget)
        mask_page.addLayout(mask_history_row)
        mask_page.addStretch(1)
        self._undo_shortcut = QShortcut(QKeySequence("Ctrl+Z"), self)
        self._redo_shortcut = QShortcut(QKeySequence("Ctrl+Y"), self)
        self._undo_shortcut.activated.connect(lambda: self._navigate_edit_history(False))
        self._redo_shortcut.activated.connect(lambda: self._navigate_edit_history(True))
        self._mask_render_timer = QTimer(self)
        self._mask_render_timer.setSingleShot(True)
        self._mask_render_timer.timeout.connect(self._render_mask)
        self.form = QFormLayout()
        self.form.setFieldGrowthPolicy(QFormLayout.FieldGrowthPolicy.AllNonFixedFieldsGrow)
        params_layout.addLayout(self.form)
        self.curve_chart = CurveChart()
        params_layout.addWidget(self.curve_chart)
        self.live_preview = QPushButton("Prévia automática")
        self.live_preview.setCheckable(True)
        self.live_preview.setChecked(True)
        self.live_preview.setToolTip("Recalcula após ajustar parâmetros; não aplica ao histórico.")
        self.live_preview.toggled.connect(self._toggle_live_preview)
        inspector_layout.addWidget(self.live_preview)
        self.defaults_button = QPushButton('Restaurar parâmetros')
        self.defaults_button.clicked.connect(self._reset_parameters)
        params_layout.addWidget(self.defaults_button)
        params_layout.addStretch(1)
        self.filter.currentTextChanged.connect(self._build_fields)
        self._build_fields(self.filter.currentText())
        row = QHBoxLayout()
        self.preview = QPushButton("Gerar prévia")
        self.preview.clicked.connect(self._preview)
        self.apply_button = QPushButton("Aplicar filtro")
        self.apply_button.clicked.connect(self._apply)
        self.undo_button = QPushButton("Desfazer")
        self.undo_button.clicked.connect(self._undo)
        self.redo_button = QPushButton("Refazer")
        self.redo_button.clicked.connect(self._redo)
        self.history_button = QPushButton("Histórico")
        self.history_button.clicked.connect(self._history)
        self.original_button = QPushButton("Voltar ao original")
        self.original_button.clicked.connect(self._original)
        self.reset = QPushButton("Descartar prévia")
        self.reset.clicked.connect(self._reset)
        self.save_button = QPushButton("Salvar como...")
        self.save_button.clicked.connect(self._save_as)
        self.close_button = QPushButton("Fechar")
        self.close_button.clicked.connect(self.reject)
        self.apply_button.setProperty("primary",True)
        self.save_button.setProperty("primary",True)
        self.preview.setToolTip("Calcular a prévia com os parâmetros atuais")
        inspector_layout.addWidget(self.preview)
        inspector_layout.addWidget(self.apply_button)
        inspector_layout.addWidget(self.reset)
        for button in (self.undo_button,self.redo_button,self.history_button,self.original_button):
            row.addWidget(button)
        row.addStretch(1)
        row.addWidget(self.save_button)
        row.addWidget(self.close_button)
        outer.addLayout(row)
        self.metrics = QLabel("Diferença: —")
        self.metrics.setProperty("role","muted")
        self.metrics.setWordWrap(True)
        status_row = QHBoxLayout()
        status_row.addWidget(self.metrics,1)
        status_row.addWidget(self.coordinates)
        outer.addLayout(status_row)
        self.status = QLabel()
        self.status.setWordWrap(True)
        self.status.setTextFormat(Qt.TextFormat.PlainText)
        outer.addWidget(self.status)
        self._start(lambda: load_restoration_image(root, path, expected), self._loaded)

    def _cancel_ai(self):
        if self._ai_runner is not None:
            self._ai_cancel_requested = True
            if self._ai_trace is not None:
                self._ai_trace.mark('cancel')
            self._ai_runner.cancel()
            self._refresh_ai_trace()
            self.status.setText('Cancelamento solicitado.')

    def _open_ai_overview(self):
        if self._worker is not None or self._clone_stroke is not None:
            return
        dialog = QDialog(self)
        dialog.setWindowTitle("ArchivIA — IA fotográfica local")
        dialog.resize(520,600)
        layout = QVBoxLayout(dialog)
        area, content = scroll_page()
        model_selector = QComboBox()
        model_selector.addItem("Kandinsky ImageSR 2.0","kandinsky-imagesr")
        model_selector.addItem("LaMa — reconstrução localizada","lama")
        model_selector.setAccessibleName("Modelo de IA local")
        model_selector.setCurrentIndex(max(0,model_selector.findData(getattr(self,"_selected_ai_model","kandinsky-imagesr"))))
        content.addWidget(QLabel("Selecione o modelo de IA"))
        content.addWidget(model_selector)
        availability = QLabel()
        availability.setWordWrap(True)
        content.addWidget(availability)
        from PySide6.QtWidgets import QStackedWidget
        stack = QStackedWidget()
        kandinsky_page = QWidget()
        kandinsky_layout = QVBoxLayout(kandinsky_page)
        kandinsky_layout.setContentsMargins(0,0,0,0)
        lama_page = QWidget()
        lama_layout = QVBoxLayout(lama_page)
        lama_layout.setContentsMargins(0,0,0,0)
        stack.addWidget(kandinsky_page)
        stack.addWidget(lama_page)
        content.addWidget(stack)
        content.addStretch(1)
        layout.addWidget(area,1)
        creativity = QSpinBox()
        creativity.setRange(0,8)
        creativity.setValue(0)
        variant_label = QLabel()
        kandinsky_layout.addWidget(variant_label)
        configure_kandinsky = QPushButton("Configurar Kandinsky...")
        kandinsky_layout.addWidget(configure_kandinsky)
        kandinsky_layout.addWidget(QLabel("Kandinsky — criatividade (0 a 8)"))
        kandinsky_layout.addWidget(creativity)
        factor_box = QComboBox()
        for factor in (1,2,4):
            factor_box.addItem(f"{factor}x", factor)
        kandinsky_layout.addWidget(QLabel("Fator de resolução"))
        kandinsky_layout.addWidget(factor_box)
        dimensions = QLabel()
        dimensions.setWordWrap(True)
        kandinsky_layout.addWidget(dimensions)
        kandinsky_layout.addWidget(QLabel("Avançado — sobreposição dos blocos"))
        overlap = QComboBox()
        for value in (25,10,50):
            overlap.addItem(f"{value}%", value)
        kandinsky_layout.addWidget(overlap)
        kandinsky_layout.addWidget(QLabel("Blocos simultâneos (1 recomendado)"))
        batch = QComboBox()
        for value in (1,2):
            batch.addItem(str(value), value)
        kandinsky_layout.addWidget(batch)
        run = QPushButton("Gerar prévia Kandinsky")
        ready, reason = False, ""
        def refresh():
            factor = factor_box.currentData()
            if self._session is None:
                run.setEnabled(False)
                return
            h,w = self._session.current.shape[:2]
            allowed = w*h*factor**2 <= MAX_OUTPUT_PIXELS
            dimensions.setText(f"Saída: {w*factor} × {h*factor} px — " + ("histórico original" if factor == 1 else "prévia e exportação independentes") + ("" if allowed else " — acima de 32 MP"))
            run.setEnabled(ready and allowed)
        def update_kandinsky():
            nonlocal ready, reason
            pref = load_preference("kandinsky-imagesr")
            provider = KandinskyProvider(pref)
            ready, reason = provider.check(Path(pref.directory)) if pref.directory else (False,"Configure o modelo.")
            variant_label.setText(f"Variante: {KANDINSKY_VARIANTS[pref.variant]}")
            if pref.variant == "gguf":
                batch.setCurrentIndex(0)
            batch.setEnabled(pref.variant != "gguf")
            run.setToolTip(reason)
            refresh()

        def open_kandinsky_settings():
            settings_dialog = QDialog(dialog)
            settings_dialog.setWindowTitle("IA fotográfica")
            settings_layout = QVBoxLayout(settings_dialog)
            settings = RestorationAiSettings(None, settings_dialog)
            settings_layout.addWidget(settings)
            close_settings = QPushButton("Voltar")
            close_settings.clicked.connect(settings_dialog.reject)
            settings_layout.addWidget(close_settings)
            settings_dialog.exec()
            update_kandinsky()
            select_model(model_selector.currentIndex())

        factor_box.currentIndexChanged.connect(refresh)
        configure_kandinsky.clicked.connect(open_kandinsky_settings)
        update_kandinsky()
        kandinsky_layout.addWidget(run)
        kandinsky_layout.addStretch(1)
        selected = {"model": "kandinsky-imagesr"}
        run.clicked.connect(dialog.accept)
        lama_layout.addWidget(heading("LaMa — reconstrução localizada"))
        hint = QLabel("Marque a área de dano em vermelho no editor. A proteção verde tem prioridade. Expansão autoriza pixels adicionais.")
        hint.setWordWrap(True)
        lama_layout.addWidget(hint)
        expansion = QSpinBox()
        expansion.setRange(0,20)
        feather = QSpinBox()
        feather.setRange(0,20)
        margin = QComboBox()
        for label,value in (("128 px",128),("64 px",64),("256 px",256),("Imagem integral",-1)):
            margin.addItem(label,value)
        for label,control in (("Expansão da máscara (px)",expansion),
                              ("Suavização interna (px)",feather),
                              ("Margem de contexto",margin)):
            lama_layout.addWidget(QLabel(label))
            lama_layout.addWidget(control)
        lama_pref = load_preference("lama")
        lama_ready, lama_reason = LamaProvider(lama_pref).check(Path(lama_pref.directory)) if lama_pref.directory else (False,"Configure o LaMa.")
        lama_run = QPushButton("Gerar prévia LaMa")
        lama_run.setEnabled(bool(lama_ready and self._session is not None and self._mask is not None and self._mask.any()))
        lama_run.setToolTip(lama_reason if not lama_ready else "Selecione dano em vermelho antes de executar.")
        def choose_lama():
            selected["model"] = "lama"
            dialog.accept()
        lama_run.clicked.connect(choose_lama)
        lama_layout.addWidget(lama_run)
        select_damage = QPushButton("Voltar e marcar dano")
        def mark_damage():
            dialog.reject()
            self.live_preview.setChecked(False)
            if self.filter.currentText() not in DAMAGE_FILTERS:
                self.filter.setCurrentText("Riscos e arranhões")
            self.mask_panel.show()
            self.inspector_tabs.setCurrentIndex(1)
            self.protect_mode.setCurrentIndex(0)
            self.mask_target.setCurrentIndex(0)
            self.mask_mode.setCurrentIndex(1)
            self._mask_mode_changed()
            self.status.setText("Marque o dano em vermelho e volte à IA fotográfica.")
        select_damage.clicked.connect(mark_damage)
        lama_layout.addWidget(select_damage)
        lama_layout.addStretch(1)
        def select_model(index):
            stack.setCurrentIndex(index)
            self._selected_ai_model = model_selector.currentData()
            ok, explanation = (ready,reason) if index == 0 else (lama_ready,lama_reason)
            availability.setText(("Disponível — " if ok else "Indisponível — ") + explanation)
        model_selector.currentIndexChanged.connect(select_model)
        select_model(model_selector.currentIndex())
        close = QPushButton("Fechar")
        close.clicked.connect(dialog.reject)
        layout.addWidget(close)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            if selected["model"] == "lama":
                self._run_lama(expansion.value(),feather.value(),None if margin.currentData()==-1 else margin.currentData())
            else:
                self._run_kandinsky(creativity.value(), factor_box.currentData(), overlap.currentData(), batch.currentData())

    def _run_lama(self, expansion=0, feather=0, margin=128):
        if self._session is None or self._worker is not None:
            return
        import numpy as np
        from PySide6.QtWidgets import QMessageBox
        pref = load_preference("lama")
        provider = LamaProvider(pref,margin=margin)
        ready,reason = provider.check(Path(pref.directory)) if pref.directory else (False,"Configure o LaMa.")
        if not ready:
            self.status.setText(reason)
            return
        self.after.finish_stroke()
        source = self._session.current
        try:
            mask = prepare_mask(source,self._mask,self._protection,expansion=expansion)
        except ValueError as exc:
            self.status.setText(str(exc))
            return
        if expansion or mask.mean() > .5:
            message = f"Reconstruir {int(mask.sum())} pixels ({100*mask.mean():.2f}% da fotografia), incluindo a expansão selecionada? Regiões protegidas permanecem intactas."
            if mask.mean() > .5:
                message += " A seleção extensa pode gerar conteúdo inventado."
            if QMessageBox.question(self,"Confirmar região LaMa",message,
                    QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                    QMessageBox.StandardButton.No) != QMessageBox.StandardButton.Yes:
                return
        self._invalidate_pending()
        self._harmony_reference_excluded = self._protection.copy() if self._protection is not None else None
        h,w,c = source.shape
        request = AiJobRequest("lama","photo_inpainting",ImageData(w,h,c,source.tobytes()),
                               mask=(mask.astype(np.uint8)*255).tobytes())
        self._ai_model = "lama"
        self._ai_factor = 1
        self._upscale_result = None
        trace = self._ai_trace = AiRunTrace(last_trace_path().with_name("lama-last.jsonl"))
        provider.trace = trace
        self._ai_cancel_requested = False
        runner = AiJobRunner(ModelRegistry({"lama":provider}))
        self._ai_runner = runner
        def operation():
            try:
                result = runner.submit(request,pref.directory).result()
                trace.mark("metrics")
                pixels = np.frombuffer(result.image.pixels,dtype=np.uint8).reshape(source.shape)
                raw = preview_difference(source,pixels)
                metadata = result.metadata
                params = dict(source="ai_local",model="lama",factor=1,expansion=expansion,
                              feather=feather,context_margin=metadata["context_margin"],
                              masked_pixels=metadata["masked_pixels"],crop_width=metadata["crop_width"],
                              crop_height=metadata["crop_height"],device=metadata["device"],
                              peak_vram_bytes=metadata["peak_vram_bytes"],
                              load_seconds=metadata["load_seconds"],inference_seconds=metadata["inference_seconds"],
                              elapsed_seconds=metadata["elapsed_seconds"],model_changed_percent=raw["changed_percent"],
                              model_mean=raw["mean"])
                trace.mark("blend")
                composed = compose_inpainting(source,pixels,mask,feather=feather)
                effective = preview_difference(source,composed)
                initial = dict(params,intensity=100,effective_changed_percent=effective["changed_percent"],
                               effective_mean=effective["mean"],effective_maximum=effective["maximum"])
                return source,pixels,mask,params,composed,preview_difference(self._source,composed),initial
            finally:
                runner.close()
        self._start(operation,self._show_ai_result)
        self._ai_clock.start()
        self._refresh_ai_trace()

    def _run_kandinsky(self, creativity, factor=1, overlap=25, tile_batch_size=1):
        if self._session is None or self._worker is not None:
            return
        import numpy as np
        pref = load_preference("kandinsky-imagesr")
        provider = KandinskyProvider(pref,creativity=creativity,overlap=overlap,tile_batch_size=tile_batch_size)
        ready,reason = provider.check(Path(pref.directory)) if pref.directory else (False,"Configure o modelo.")
        if not ready:
            self.status.setText(reason)
            return
        self.after.finish_stroke()
        if factor == 1:
            self._invalidate_pending()
        else:
            self._preview_timer.stop()
            self._preview_requests.invalidate()
        source = self._session.current if factor == 1 else self._visible_result()
        protection = self._protection.copy() if self._protection is not None else None
        h,w,c = source.shape
        if factor not in (1,2,4) or w*h*factor**2 > MAX_OUTPUT_PIXELS:
            self.status.setText("Fator incompatível com o limite de 32 MP.")
            return
        request = AiJobRequest("kandinsky-imagesr","smart_cleanup" if factor == 1 else "image_upscale",ImageData(w,h,c,source.tobytes()),factor=factor)
        self._ai_factor = factor
        self._ai_variant = pref.variant
        self._ai_model = 'kandinsky-imagesr'
        self._upscale_result = None
        trace = self._ai_trace = AiRunTrace()
        provider.trace = trace
        self._ai_cancel_requested = False
        runner = AiJobRunner(ModelRegistry({"kandinsky-imagesr":provider}))
        self._ai_runner = runner
        def operation():
            try:
                result = runner.submit(request,pref.directory).result()
                trace.mark('metrics')
                pixels = np.frombuffer(result.image.pixels,dtype=np.uint8).reshape(h*factor,w*factor,c)
                if factor != 1:
                    trace.mark('blend')
                    return prepare_upscale(source,pixels,factor,protection), result.metadata
                raw_metrics = preview_difference(source,pixels)
                metadata = result.metadata
                params = {"source": "ai_local", "creativity": creativity,
                          "factor": 1, "device": metadata["device"], "variant": metadata["variant"],
                          "overlap": overlap, "tile_batch_size": tile_batch_size,
                          "load_seconds": metadata["load_seconds"],
                          "inference_seconds": metadata["inference_seconds"],
                          "elapsed_seconds": metadata["elapsed_seconds"],
                          "model_changed_percent": raw_metrics["changed_percent"],
                          "model_mean": raw_metrics["mean"]}
                trace.mark('blend')
                composed = blend_ai_result(source, pixels, 100, protection)
                effective = preview_difference(source, composed)
                initial = dict(params, intensity=100, effective_changed_percent=effective['changed_percent'], effective_mean=effective['mean'], effective_maximum=effective['maximum'])
                return source, pixels, protection, params, composed, preview_difference(self._source, composed), initial
            finally:
                runner.close()
        self._start(operation,self._show_ai_result if factor == 1 else self._accept_upscale_result)
        self._ai_clock.start()
        self._refresh_ai_trace()

    def _refresh_ai_trace(self):
        if self._ai_trace is None:
            return
        stage, elapsed, stage_elapsed, log_ok = self._ai_trace.snapshot()
        if stage in TERMINAL:
            self._hide_ai_progress()
            return
        model = "LaMa" if self._ai_model == "lama" else (
            f"Kandinsky ImageSR {self._ai_factor}x · {KANDINSKY_VARIANTS[self._ai_variant]}"
        )
        self.ai_progress.update_run(model, stage, elapsed, stage_elapsed)
        self.preview_origin.hide()
        self.ai_progress.show()
        if stage not in ("cancel", "stopping"):
            self.status.setText(f"Log: {self._ai_trace.path}" if log_ok else "Registro em memória — não foi possível gravar o log.")

    def _hide_ai_progress(self):
        self._ai_clock.stop()
        self.ai_progress.hide()
        self.preview_origin.show()

    def _accept_upscale_result(self, payload):
        if self._ai_cancel_requested:
            self._worker_failed("JobCancelled: Processamento cancelado.")
            return
        self._upscale_result = payload
        self._ai_trace.mark("render")
        self._refresh_ai_trace()
        self._ai_clock.stop()

    def _open_upscale_result(self):
        payload, self._upscale_result = self._upscale_result, None
        if payload is None:
            return
        from .gui_restoration_upscale import UpscaleDialog
        try:
            pixels, metadata = payload
            dialog = UpscaleDialog(pixels, metadata, self._source_path, self)
            self._ai_trace.mark("done")
            self.preview_origin.setText("IA LOCAL — ampliação independente concluída")
            self.status.setText("Histórico e máscaras preservados.")
            dialog.exec()
        except Exception as exc:
            self._ai_trace.mark("failed", detail=type(exc).__name__)
            self.preview_origin.setText("IA LOCAL — falha ao abrir a prévia ampliada")
            self.status.setText(f"{type(exc).__name__}: {str(exc)[:250]}")

    def _clear_ai_cache(self):
        self._ai_cache = None
        self.ai_intensity_panel.hide()
        self._harmony_cache = None
        self._harmony_reference_excluded = None
        self.harmony_panel.hide()

    def _show_ai_result(self, payload):
        trace = self._ai_trace
        try:
            if self._ai_cancel_requested:
                raise JobCancelled("Processamento cancelado.")
            source, neural, protection, params, composed, metrics, initial = payload
            if self._session is None or self._session.current is not source:
                raise ValueError("Entrada alterada durante a inferência.")
            trace.mark("render")
            self._refresh_ai_trace()
            self._ai_cache = (source, neural, protection, dict(params))
            for control in (self.ai_intensity_slider, self.ai_intensity_value):
                blocked = control.blockSignals(True)
                try:
                    control.setValue(100)
                finally:
                    control.blockSignals(blocked)
            name = "LaMa — reconstrução localizada" if params.get("model") == "lama" else "Kandinsky ImageSR 1x"
            self._show_result((composed, metrics, name, initial))
            self.ai_intensity_panel.show()
            self._harmony_cache = None
            self.harmony_enabled.setChecked(False)
            self.harmony_panel.setVisible(params.get("model") == "lama")
            trace.mark("done")
            self._hide_ai_progress()
        except Exception as exc:
            self._invalidate_pending()
            self._worker_failed(f"{type(exc).__name__}: {str(exc)[:250]}")

    def _change_ai_intensity(self, intensity):
        if (self._ai_cache is None or self._worker is not None
                or self._session is None or self._session.pending is None):
            return
        if self._session.current is not self._ai_cache[0]:
            self._invalidate_pending()
            return
        try:
            self._compose_ai_preview(intensity)
        except Exception as exc:
            self._invalidate_pending()
            self.preview_origin.setText("IA LOCAL — falha na composição da intensidade")
            self.status.setText(f"{type(exc).__name__}: {str(exc)[:250]}")

    def _refresh_harmony(self, checked=False):
        if (self._ai_cache is None or self._worker is not None or
                self._session is None or self._session.pending is None):
            return
        source, neural, mask, params = self._ai_cache
        if params.get("model") != "lama" or source is not self._session.current:
            return
        options = dict(strength=self.harmony_strength.value() if self.harmony_enabled.isChecked() else 0,
                       radius=self.harmony_radius.value(),
                       luminosity=self.harmony_luminosity.isChecked(),
                       chroma=self.harmony_chroma.isChecked())
        intensity = self.ai_intensity_value.value()
        previous = self._harmony_cache
        excluded = self._harmony_reference_excluded
        self.status.setText("Calculando harmonização cromática local…")
        def operation():
            adjusted, stats = harmonize_local(source,neural,mask,
                reference_excluded=excluded,**options)
            return adjusted,dict(harmony_strength=options["strength"],
                harmony_radius=options["radius"],
                harmony_luminosity=options["luminosity"],
                harmony_chroma=options["chroma"],**stats)
        def accepted(payload):
            if self._ai_cache is None or self._session.current is not source:
                return
            try:
                self._harmony_cache = payload
                self._compose_ai_preview(intensity)
            except Exception as exc:
                self._harmony_cache = previous
                self.status.setText(f"Falha na harmonização: {str(exc)[:200]}")
        self._start(operation,accepted)

    def _compose_ai_preview(self, intensity):
        source, neural, protection, base_params = self._ai_cache
        lama = base_params.get("model") == "lama"
        harmony_params = {}
        if lama and self._harmony_cache is not None:
            neural,harmony_params = self._harmony_cache
        result = (compose_inpainting(source,neural,protection,intensity=intensity,feather=base_params["feather"])
                  if lama else blend_ai_result(source, neural, intensity, protection))
        effective = preview_difference(source, result)
        params = dict(base_params, **harmony_params, intensity=intensity,
                      effective_changed_percent=effective["changed_percent"],
                      effective_mean=effective["mean"],
                      effective_maximum=effective["maximum"])
        for control in (self.ai_intensity_slider, self.ai_intensity_value):
            blocked = control.blockSignals(True)
            try:
                control.setValue(intensity)
            finally:
                control.blockSignals(blocked)
        self._show_result((result, preview_difference(self._source, result),
                           "LaMa — reconstrução localizada" if lama else "Kandinsky ImageSR 1x", params))
        self.status.setText("Prévia IA pronta — intensidade ajustável sem nova inferência.")
        self._update_history_buttons()

    def _toggle_fullscreen(self):
        if self.isFullScreen():
            if getattr(self, "_was_maximized", False):
                self.showMaximized()
            else:
                self.showNormal()
            self.fullscreen_button.setText("Tela cheia")
        else:
            self._was_maximized = self.isMaximized()
            self.showFullScreen()
            self.fullscreen_button.setText("Sair da tela cheia")

    def _queue_sync(self, source):
        if not self._syncing and self._source is not None:
            self._sync_source = source
            self._sync_timer.start(0)

    def _sync_pending(self):
        source = self._sync_source
        if source is None or self._syncing:
            return
        self._syncing = True
        try:
            target = self.after if source is self.before else self.before
            target.match_view(source)
        finally:
            self._syncing = False

    def _zoom(self, method):
        self._syncing = True
        try:
            getattr(self.before, method)()
            self.after.match_view(self.before)
        finally:
            self._syncing = False

    def _begin_measure(self):
        if self._source is None or self._worker is not None:
            return
        self._measure_points.clear()
        self.before.clear_guides()
        self.before.set_measurement(True)
        self.status.setText("Clique na primeira e na última linha no painel Original.")

    def _measure_point(self, y):
        if not self.before.measuring:
            return
        self._measure_points.append(y)
        self.before.add_guide(y)
        if len(self._measure_points) < 2:
            self.status.setText("Clique na última linha.")
            return
        self.before.set_measurement(False)
        lines, ok = QInputDialog.getInt(self, "Medir período",
            "Quantas linhas foram contadas, incluindo as duas extremidades?", 11, 2, 10000)
        if ok:
            try:
                period = measured_period(*self._measure_points, lines)
                field = self._fields["period"]
                if not field.minimum() <= period <= field.maximum():
                    raise ValueError("Período fora do intervalo do filtro.")
                field.setValue(period)
                self.status.setText(f"Período medido: {period:.2f} px. Gere a prévia.")
            except ValueError as exc:
                self.status.setText(str(exc))
        else:
            self.status.setText("Medição cancelada.")
        self.before.clear_guides()

    def _detect(self):
        if self._source is None or self._worker is not None:
            return
        source = self._session.current[:, :, :3]
        self._start(lambda: restoration.analyze_horizontal_bands(source, max_period=128, limit=10),
                    self._show_candidates)

    def _show_candidates(self, candidates):
        self._peak_data = candidates
        self.graph.setEnabled(bool(candidates))
        self.candidates.blockSignals(True)
        self.candidates.clear()
        self.candidates.addItem("Selecione um período…" if candidates else "Nenhum pico detectado", None)
        for item in candidates:
            self.candidates.addItem(f"{item['period']:.2f} px | amplitude {item['amplitude']:.2f} | razão {item['spectral_ratio']:.1f}",
                                    item["period"])
        self.candidates.blockSignals(False)
        self.status.setText("Selecione um candidato; a análise não confirma que seja um dano.")

    def _show_graph(self):
        if not self._peak_data:
            return
        dialog = QDialog(self)
        dialog.setWindowTitle('FFT — Picos detectados')
        layout = QVBoxLayout(dialog)
        layout.addWidget(PeakChart(self._peak_data, dialog))
        close = QPushButton('Fechar')
        close.clicked.connect(dialog.accept)
        layout.addWidget(close)
        dialog.exec()

    def _select_candidate(self, index):
        value = self.candidates.itemData(index)
        if value is not None and "period" in self._fields:
            self._fields["period"].setValue(value)

    def _clear_regional_mask(self):
        self._regional_profile_cache = None
        self._regional_profile_reviewed = False
        self.regional_profile_info.setText("Analise e revise o perfil antes da prévia.")
        self._regional_comparison = None
        self._regional_residual_cache = None
        self._regional_residual_reviewed = False
        self.regional_residual_info.setText("Analise e revise o mapa antes da prévia.")
        self._regional_mask_cache = None
        self.regional_mask_info.setText("Gere e revise a máscara antes da prévia.")

    def _regional_method_changed(self, *_args):
        method = self.regional_method.currentData()
        contextual = method in ("contextual","hybrid")
        self.regional_context_panel.setVisible(contextual)
        self.regional_residual_panel.setVisible(method == "residual")
        self.regional_profile_panel.setVisible(method in ("profile_remaining","profile_full"))
        if self.filter.currentText() == REGIONAL_FILTER:
            self._regional_geometry_changed()

    def _regional_geometry_changed(self, *_args):
        if self.filter.currentText() != REGIONAL_FILTER:
            return
        self._invalidate_pending(keep_regional=True,keep_regional_mask=False)

    def _generate_regional_mask(self):
        if (self._session is None or self._worker is not None
                or self.filter.currentText() != REGIONAL_FILTER
                or self.regional_method.currentData() not in ("contextual","hybrid")
                or self._stroke_target is not None):
            return
        period = self.regional_candidates.currentData()
        if period is None:
            return
        self._invalidate_pending(keep_regional=True,keep_regional_mask=False)
        self.protect_mode.setCurrentIndex(0)
        source = self._session.current
        protection = self._protection.copy() if self._protection is not None else None
        width = self.regional_width.value() or None
        margin = self.regional_margin.value()
        revision = self._preview_requests.take()
        def operation():
            return propose_band_mask(source,period=period,width=width,
                                     margin=margin,protected_mask=protection)
        def accepted(payload):
            if not self._preview_requests.accepts(revision) or self._session.current is not source:
                return
            geometry,writable,report = payload
            if report["status"] != "review_required":
                reasons = {
                    "unsupported_or_ambiguous_period":"Período sem evidência suficiente.",
                    "undetermined_narrow_profile":"Não foi possível delimitar uma faixa estreita.",
                    "width_limit":"Largura ou margem acima do limite.",
                    "coverage_limit":"Máscara acima de 35% da imagem.",
                    "empty_geometry":"Nenhuma linha delimitada.",
                    "no_writable_pixels":"Nenhum pixel disponível para reconstrução.",
                }
                self.regional_mask_info.setText(reasons.get(report["reason"],"Máscara indisponível."))
                self.status.setText("Ajuste a seleção ou use a atenuação regional.")
                self._update_history_buttons()
                return
            geometry.setflags(write=False)
            writable.setflags(write=False)
            self._regional_mask_cache = (source,period,geometry,writable,report)
            self.regional_mask_info.setText(
                f"{report['line_count']} faixas | largura {report['width_px']:.1f} px | "
                f"área {report['coverage_percent']:.1f}% | tratável {report['writable_percent']:.1f}%. "
                "Revise a sobreposição vermelha. Gerar prévia confirma a seleção para teste.")
            self._render_mask()
            self.status.setText("Máscara proposta — nenhuma alteração aplicada.")
            self._update_history_buttons()
        self._start(operation,accepted)

    def _residual_channel_changed(self, *_args):
        if self.filter.currentText() != REGIONAL_FILTER or self.regional_method.currentData() != "residual":
            return
        self._regional_residual_reviewed = False
        self._invalidate_pending(keep_regional=True)
        self._update_residual_info()
        self._update_history_buttons()

    def _residual_eligible_count(self):
        if self._regional_residual_cache is None:
            return 0
        report = self._regional_residual_cache[2]
        channel = self.regional_residual_channel.currentData()
        names = ("luma","chroma") if channel == "both" else (channel,)
        return sum(any((cell_value(c,n) or 0.)>0 for n in names)
                   for c in report["cells"])

    def _update_residual_info(self):
        if self._regional_residual_cache is None:
            self.regional_residual_info.setText("Analise e revise o mapa antes da prévia.")
            return
        report = self._regional_residual_cache[2]
        count = self._residual_eligible_count()
        detail = ("Nenhum componente elegível." if not count else
                  "Mapa revisado. Gere a prévia." if self._regional_residual_reviewed else
                  "Revise e confirme o mapa.")
        self.regional_residual_info.setText(
            f"{report['rows']} × {report['columns']} regiões | "
            f"{count}/{len(report['cells'])} elegíveis para os componentes escolhidos. {detail}")

    def _analyze_regional_residual(self):
        if (self._session is None or self._worker is not None or self._stroke_target is not None
                or self.filter.currentText() != REGIONAL_FILTER
                or self.regional_method.currentData() != "residual"):
            return
        period = self.regional_candidates.currentData()
        if period is None:
            return
        self._invalidate_pending(keep_regional=True,keep_regional_mask=False)
        self.protect_mode.setCurrentIndex(0)
        source = self._session.current
        protection = self._protection.copy() if self._protection is not None else None
        revision = self._preview_requests.take()
        def accepted(report):
            if not self._preview_requests.accepts(revision) or self._session.current is not source:
                return
            self._regional_residual_cache = (source,period,report)
            self._regional_residual_reviewed = False
            self._update_residual_info()
            self.status.setText("Análise residual concluída — revise o mapa; nenhum pixel alterado.")
            self._update_history_buttons()
        self._start(lambda: diagnose_local_band_residual(source,period=period,
                    excluded_mask=protection),accepted)

    def _review_regional_residual(self):
        cache = self._regional_residual_cache
        if (self._session is None or self._worker is not None or cache is None
                or self._stroke_target is not None or self.filter.currentText() != REGIONAL_FILTER
                or self.regional_method.currentData() != "residual"
                or cache[0] is not self._session.current
                or cache[1] != self.regional_candidates.currentData()):
            return
        self._invalidate_pending(keep_regional=True)
        self._regional_residual_reviewed = False
        dialog = ResidualMapDialog(array_to_image(cache[0]),cache[2],self)
        channel = self.regional_residual_channel.currentData()
        dialog.selector.setCurrentIndex(1 if channel == "chroma" else 0)
        try:
            confirmed = dialog.exec() == QDialog.DialogCode.Accepted
        finally:
            dialog.deleteLater()
        if self._regional_residual_cache is cache and self._session.current is cache[0]:
            self._regional_residual_reviewed = bool(confirmed and self._residual_eligible_count())
            self._update_residual_info()
            self._update_history_buttons()

    def _comparison_ready(self):
        return (self._regional_comparison is not None and self._session is not None
                and self._session.pending is not None
                and self._session.current is self._regional_comparison[0]
                and self._session.pending[0] is self._regional_comparison[1])

    def _compare_regional_residual(self):
        if (self._worker is not None or self._stroke_target is not None
                or self.filter.currentText() != REGIONAL_FILTER
                or self.regional_method.currentData() != "residual" or not self._comparison_ready()):
            return
        before,after,report = self._regional_comparison
        dialog = ResidualComparisonDialog(array_to_image(before),array_to_image(after),report,self)
        try:
            dialog.exec()
        finally:
            dialog.deleteLater()

    def _preview_regional_residual(self, period):
        cache = self._regional_residual_cache
        if (not self._regional_residual_reviewed or cache is None
                or cache[0] is not self._session.current or cache[1] != period
                or not self._residual_eligible_count()):
            self.status.setText("Analise e confirme o mapa residual antes da prévia.")
            return
        self._invalidate_pending(keep_regional=True)
        self.protect_mode.setCurrentIndex(0)
        source = self._session.current
        original = self._source
        protection = self._protection.copy() if self._protection is not None else None
        strength = self._fields["strength_percent"].value()
        channel = self.regional_residual_channel.currentData()
        refine = self.regional_residual_refine.isChecked()
        revision = self._preview_requests.take()
        def operation():
            result,report = preview_local_band_correction(source,period=period,
                strength_percent=strength,correct_luma=channel!="chroma",
                correct_chroma=channel!="luma",protected_mask=protection,
                refine_persistent=refine)
            if report["status"] != "preview_ready" or not report["changed_pixels"]:
                return None
            params = dict(band_method="residual",period=report["period"],
                          strength_percent=strength,residual_channel=channel,
                          band_regions=report["eligible_cells"],band_total_regions=report["analyzed_cells"],
                          max_applied_shift=report["max_applied_shift"],changed_pixels=report["changed_pixels"])
            params["refine_persistent"] = refine
            if refine:
                for key,value in report["refinement"].items():
                    params[f"refinement_{key}"] = value
            for name,metric in report["channels"].items():
                for key in ("components","before_rms","after_rms","reduction_percent"):
                    if metric[key] is not None:
                        params[f"residual_{name}_{key}"] = metric[key]
            if protection is not None:
                params["pixels_protegidos"] = int(protection.sum())
            return (result,preview_difference(original,result),REGIONAL_FILTER,params),report
        def accepted(payload):
            if not self._preview_requests.accepts(revision) or self._session.current is not source:
                return
            if payload is None:
                self.status.setText("Nenhuma alteração residual elegível nesta intensidade.")
                self._update_history_buttons()
                return
            preview,report = payload
            self._show_result(preview)
            self._regional_comparison = (source,self._session.pending[0],report)
            self._update_history_buttons()
        self._start(operation,accepted)

    def _profile_mode(self):
        return "remaining" if self.regional_method.currentData()=="profile_remaining" else "full"

    def _profile_entries(self):
        if self._regional_profile_cache is None:
            return []
        return eligible_profiles(self._regional_profile_cache[2],self._profile_mode(),
                                 self.regional_profile_channel.currentData())

    def _profile_ready(self):
        cache = self._regional_profile_cache
        return bool(self._regional_profile_reviewed and cache is not None
                    and self._session is not None and cache[0] is self._session.current
                    and cache[1]==self.regional_candidates.currentData() and self._profile_entries())

    def _update_profile_info(self):
        if self._regional_profile_cache is None:
            self.regional_profile_info.setText("Analise e revise o perfil antes da prévia.")
            return
        count = len(self._profile_entries())
        detail = ("Perfil revisado. Gere a prévia." if self._profile_ready() else
                  "Revise e confirme o perfil." if count else "Nenhum perfil elegível.")
        self.regional_profile_info.setText(f"{count} regiões/canais elegíveis. {detail}")

    def _profile_channel_changed(self,*args):
        if self.filter.currentText()!=REGIONAL_FILTER or self.regional_method.currentData() not in ("profile_remaining","profile_full"):
            return
        self._regional_profile_reviewed = False
        self._invalidate_pending(keep_regional=True)
        self._update_profile_info()

    def _analyze_regional_profile(self):
        if (self._session is None or self._worker is not None or self._stroke_target is not None
                or self.filter.currentText()!=REGIONAL_FILTER
                or self.regional_method.currentData() not in ("profile_remaining","profile_full")):
            return
        period = self.regional_candidates.currentData()
        index = self.regional_candidates.currentIndex()-1
        if period is None or not 0<=index<len(self._regional_data):
            return
        item = self._regional_data[index]
        orders = sorted({1}|{v["order"] for v in item["harmonics"] if v["order"]/period<.5})
        self._invalidate_pending(keep_regional=True,keep_regional_mask=False)
        self.protect_mode.setCurrentIndex(0)
        source = self._session.current
        protection = self._protection.copy() if self._protection is not None else None
        revision = self._preview_requests.take()
        def accepted(report):
            if not self._preview_requests.accepts(revision) or self._session.current is not source:
                return
            self._regional_profile_cache = (source,period,report)
            self._regional_profile_reviewed = False
            self._update_profile_info()
            self.status.setText("Perfil analisado — nenhum pixel alterado.")
            self._update_history_buttons()
        self._start(lambda: diagnose_periodic_profile(source,period=period,
                    modeled_orders=orders,excluded_mask=protection),accepted)

    def _review_regional_profile(self):
        cache = self._regional_profile_cache
        if (self._session is None or self._worker is not None or cache is None
                or self._stroke_target is not None or self.filter.currentText()!=REGIONAL_FILTER
                or self.regional_method.currentData() not in ("profile_remaining","profile_full")
                or cache[0] is not self._session.current or cache[1]!=self.regional_candidates.currentData()):
            return
        self._invalidate_pending(keep_regional=True)
        self._regional_profile_reviewed = False
        dialog = ProfileReviewDialog(cache[2],self._profile_mode(),
                                     self.regional_profile_channel.currentData(),self)
        try:
            confirmed = dialog.exec()==QDialog.DialogCode.Accepted
        finally:
            dialog.deleteLater()
        if self._regional_profile_cache is cache and self._session.current is cache[0]:
            self._regional_profile_reviewed = bool(confirmed and self._profile_entries())
            self._update_profile_info()
            self._update_history_buttons()

    def _preview_regional_profile(self,period):
        if not self._profile_ready():
            self.status.setText("Analise e confirme o perfil antes da prévia.")
            return
        cache = self._regional_profile_cache
        self._invalidate_pending(keep_regional=True)
        self.protect_mode.setCurrentIndex(0)
        source,original = self._session.current,self._source
        protection = self._protection.copy() if self._protection is not None else None
        strength = self._fields["strength_percent"].value()
        channel = self.regional_profile_channel.currentData()
        mode,method = self._profile_mode(),self.regional_method.currentData()
        max_shift = self.regional_profile_max_shift.value()
        orders = cache[2]["modeled_orders"]
        revision = self._preview_requests.take()
        def operation():
            import math
            result,report = preview_periodic_profile_correction(source,period=period,
                modeled_orders=orders,mode=mode,strength_percent=strength,
                correct_luma=channel!="chroma",correct_chroma=channel!="luma",
                protected_mask=protection,max_shift=max_shift)
            if report["status"]!="preview_ready" or not report["changed_pixels"]:
                return None,report["status"]
            params = dict(band_method=method,period=period,strength_percent=strength,
                profile_channel=channel,profile_orders=",".join(map(str,orders)),
                band_regions=report["eligible_cells"],band_total_regions=report["rows"]*report["columns"],
                changed_pixels=report["changed_pixels"],
                max_applied_shift=report["max_applied_shift"],
                profile_max_shift=report["max_shift"],
                profile_shift_limited_pixels=report["shift_limited_pixels"])
            for name in ("luma","red_green","blue_green"):
                metrics = [r["channels"][name] for r in report["regions"] if name in r["channels"]]
                if metrics:
                    for key in ("before","after"):
                        params[f"profile_{name}_{key}"] = math.sqrt(
                            sum(m[key+"_rms"]**2 for m in metrics)/len(metrics))
                        for component in ("full","remaining"):
                            params[f"profile_{name}_{component}_{key}"] = math.sqrt(
                                sum(m[f"{component}_{key}_rms"]**2 for m in metrics)/len(metrics))
            if protection is not None:
                params["pixels_protegidos"] = int(protection.sum())
            return (result,preview_difference(original,result),REGIONAL_FILTER,params),report["status"]
        def accepted(payload):
            if not self._preview_requests.accepts(revision) or self._session.current is not source:
                return
            preview,status = payload
            if preview is None:
                labels = {"rejected_by_measurement":"Prévia rejeitada pela medição do perfil.",
                          "no_eligible_components":"Nenhum componente elegível.",
                          "no_changes":"Nenhuma alteração nesta intensidade.",
                          "insufficient_context":"Contexto insuficiente."}
                self.status.setText(labels.get(status,"Prévia indisponível."))
                self._update_history_buttons()
                return
            self._show_result(preview)
            self._update_history_buttons()
        self._start(operation,accepted)

    def _clear_regional_diagnosis(self):
        self._clear_regional_mask()
        self._regional_data = []
        blocked = self.regional_candidates.blockSignals(True)
        self.regional_candidates.clear()
        self.regional_candidates.addItem("Selecione um padrão…",None)
        self.regional_candidates.blockSignals(blocked)
        self.regional_info.setText("Analise a imagem atual para identificar linhas periódicas.")
        self.regional_details.clear()

    def _detect_regional(self):
        if self._session is None or self._worker is not None or self.filter.currentText() != REGIONAL_FILTER or self._stroke_target is not None:
            return
        self._invalidate_pending()
        self.protect_mode.setCurrentIndex(0)
        source = self._session.current
        protection = self._protection.copy() if self._protection is not None else None
        revision = self._preview_requests.take()
        def accepted(report):
            if not self._preview_requests.accepts(revision) or self._session.current is not source:
                return
            self._show_regional_candidates(report)
        self._start(lambda: diagnose_horizontal_bands(source,excluded_mask=protection),accepted)

    def _show_regional_candidates(self, report):
        self._regional_data = report["candidates"]
        blocked = self.regional_candidates.blockSignals(True)
        self.regional_candidates.clear()
        self.regional_candidates.addItem("Selecione um padrão…",None)
        for item in self._regional_data:
            self.regional_candidates.addItem(f"{item['period']:.2f} px — {item['support_fraction']:.0%} das regiões",item["period"])
        self.regional_candidates.blockSignals(blocked)
        messages = {
            "candidate": "Padrão candidato detectado. Selecione-o para revisar.",
            "review": "Evidência ambígua ou padrões concorrentes. Revise antes de tratar.",
            "none": "Nenhum padrão periódico com evidência suficiente.",
            "insufficient_context": "Contexto insuficiente para diagnóstico regional.",
        }
        self.regional_info.setText(messages[report["status"]])
        self.regional_details.clear()
        self.status.setText("Análise concluída. Padrões naturais também podem ser detectados.")
        self._update_history_buttons()

    def _regional_selection_changed(self, *_args):
        if self.filter.currentText() != REGIONAL_FILTER:
            return
        self._invalidate_pending(keep_regional=True,keep_regional_mask=False)
        index = self.regional_candidates.currentIndex()-1
        if not 0 <= index < len(self._regional_data):
            self.regional_details.clear()
            return
        item = self._regional_data[index]
        width = item["profile_width_px"]
        polarity = {"bright":"clara","dark":"escura"}.get(item["profile_polarity"],"indeterminada")
        text = (f"Espaçamento: {item['period']:.2f} px | amplitude: {item['amplitude']:.2f}\n"
                f"Regiões alinhadas: {item['support_fraction']:.0%} | coerência: {item['phase_coherence']:.2f}")
        if width is not None:
            text += f"\nLargura estimada: {width:.1f} px | faixa {polarity}"
        else:
            text += "\nLargura indeterminada"
        self.regional_details.setText(text)

    def _preview_regional(self):
        if self._session is None or self._worker is not None or self._stroke_target is not None or self.filter.currentText() != REGIONAL_FILTER:
            return
        period = self.regional_candidates.currentData()
        if period is None:
            self.status.setText("Detecte e selecione um padrão antes de gerar a prévia.")
            return
        method = self.regional_method.currentData()
        if method == "residual":
            self._preview_regional_residual(period)
            return
        if method in ("profile_remaining","profile_full"):
            self._preview_regional_profile(period)
            return
        cache = self._regional_mask_cache
        if method != "spectral" and (cache is None or cache[0] is not self._session.current or cache[1] != period):
            self.status.setText("Gere e revise a máscara das linhas antes da prévia.")
            return
        self._invalidate_pending(keep_regional=True)
        self.protect_mode.setCurrentIndex(0)
        source = self._session.current
        protection = self._protection.copy() if self._protection is not None else None
        strength = self._fields["strength_percent"].value()
        mix = 100 if method == "contextual" else self.regional_mix.value()
        direction = self.regional_direction.currentData()
        revision = self._preview_requests.take()
        original = self._source
        def operation():
            if method == "spectral":
                result, correction, residual = restoration.preview_horizontal_bands(
                    source,period=period,strength_percent=strength,protected_mask=protection)
                params = dict(band_method="spectral",max_applied_shift=correction["max_applied_shift"])
            else:
                _,_,geometry,writable,proposal = cache
                result, correction, residual = preview_band_hybrid(
                    source,geometry,period=period,writable_mask=writable,protected_mask=protection,
                    strength_percent=strength,context_percent=mix,direction=direction)
                params = dict(band_method=method,context_percent=mix,direction=direction,
                    band_width_px=proposal["width_px"],band_center_px=proposal["center_px"],
                    band_mask_pixels=correction["geometry_pixels"],band_writable_pixels=correction["writable_pixels"],
                    reconstructed_pixels=correction["reconstructed_pixels"],
                    skipped_context_pixels=correction["skipped_context_pixels"],
                    directional_pixels=correction["directional_pixels"])
            params.update(period=correction["period"], strength_percent=strength,
                band_before_rms=residual["before_rms"],band_after_rms=residual["after_rms"],
                band_regions=residual["compared_strips"],band_total_regions=residual["total_strips"],
                changed_pixels=correction["changed_pixels"])
            if residual["reduction_percent"] is not None:
                params["band_reduction_percent"] = residual["reduction_percent"]
            if protection is not None:
                params["pixels_protegidos"] = int(protection.sum())
            return result,preview_difference(original,result),REGIONAL_FILTER,params
        def accepted(payload):
            if self._preview_requests.accepts(revision) and self._session.current is source:
                self._show_result(payload)
        self._start(operation,accepted)

    def _histograms(self):
        if self._session is None or self._worker is not None:
            return
        original, result = self._source, self._visible_result()
        self._start(lambda: (restoration_detail.image_histograms(original),
                             restoration_detail.image_histograms(result)), self._show_histograms)

    def _show_histograms(self, payload):
        dialog = QDialog(self)
        dialog.setWindowTitle("Histogramas — original e resultado")
        layout = QVBoxLayout(dialog)
        chart = HistogramChart(*payload)
        channel = QComboBox()
        for label, key in (("Luminosidade (luma)", "Y"), ("Vermelho", "R"), ("Verde", "G"), ("Azul", "B")):
            channel.addItem(label, key)
        channel.currentIndexChanged.connect(lambda _: chart.set_channel(channel.currentData()))
        layout.addWidget(channel)
        layout.addWidget(chart)
        close = QPushButton("Fechar")
        close.clicked.connect(dialog.accept)
        layout.addWidget(close)
        dialog.exec()
        self.status.setText("Histogramas calculados sobre a imagem inteira, sem sobreposições.")

    def _update_curve_chart(self, *_args):
        if self.filter.currentText() == "Curvas RGB" and all(k in self._fields for k in ("black","shadows","midtones","highlights","white")):
            self.curve_chart.set_values([self._fields[k].value() for k in ("black","shadows","midtones","highlights","white")])

    def _reset_parameters(self):
        if (self._worker is not None and not self._live_worker) or self._clone_stroke is not None:
            return
        for key, _, _, _, default, _ in FILTERS.get(self.filter.currentText(), ('', ()))[1]:
            self._fields[key].setValue(default)
        if self.filter.currentText() == REGIONAL_FILTER:
            self.regional_width.setValue(0)
            self.regional_margin.setValue(0)
            self.regional_mix.setValue(70)
            self.regional_direction.setCurrentIndex(0)
            self.regional_residual_channel.setCurrentIndex(0)
            self.regional_profile_channel.setCurrentIndex(0)
            self.regional_profile_max_shift.setValue(8)
        if self.filter.currentText() == 'Pincel de clonagem':
            self.clone_width.setValue(20)
            self.clone_opacity.setValue(1.0)
            self.clone_hardness.setValue(.75)

    def _build_fields(self, name):
        self.navigator.select_tool(name)
        self.tool_heading.setText(name)
        self.inspector_tabs.setCurrentIndex(0)
        self.after.finish_stroke()
        self._reset_clone_source()
        self.clone_panel.setVisible(name == 'Pincel de clonagem')
        while self.form.rowCount():
            self.form.removeRow(0)
        self._fields = {}
        self._field_sliders = {}
        self.before.set_measurement(False)
        self.before.clear_guides()
        self.fft_panel.setVisible(name == "Linhas horizontais (FFT)")
        self.regional_panel.setVisible(name == REGIONAL_FILTER)
        self.mask_panel.setVisible(name in MASK_FILTERS)
        self.curve_chart.setVisible(name == "Curvas RGB")
        automatic = name in ("Poeira e partículas", "Riscos e arranhões")
        self.mask_detect.setVisible(automatic)
        self.threshold_control.setVisible(automatic)
        self.mask_target.setVisible(name == "Manchas cromáticas")
        self._clear_mask()
        self._mask_mode_changed()
        self._refresh_clone_highlight()
        self.mask_target.setCurrentIndex(1 if name == "Equilíbrio de branco" else 0)
        for key, label, low, high, default, step in FILTERS.get(name, ('', ()))[1]:
            integer = key in ("strength_percent", "harmonics", "max_width", "tiles", "iterations", "red", "green", "blue") or (key == "radius" and name not in ("Nitidez seletiva", "Desfoque seletivo", "Correção de desfoque")) or (name in ("Níveis RGB", "Curvas RGB") and key != "gamma")
            field = ChannelField() if key == "channel" else QSpinBox() if integer else QDoubleSpinBox()
            if isinstance(field, QDoubleSpinBox):
                field.setDecimals(2)
            if key == "period" and self._source is not None:
                high = min(high, self._source.shape[0] / 3)
            if key == "radius" and name == "Linhas horizontais (adaptativo)" and self._source is not None:
                high = min(high, (self._source.shape[0]-1)//2)
            if key != "channel":
                field.setRange(low, high)
                field.setSingleStep(step)
            field.setValue(default)
            if key == 'channel':
                self.form.addRow(label,field)
            else:
                control, slider = slider_field(label,field)
                self.form.addRow(control)
                self._field_sliders[key] = slider
            self._fields[key] = field
            field.valueChanged.connect(self._parameter_changed)
            field.valueChanged.connect(self._update_curve_chart)
        self._update_curve_chart()
        self._invalidate_pending()
        if hasattr(self, 'preview'):
            self._update_history_buttons()

    def _make_shape_selector(self):
        box = QComboBox()
        for label, key in (("Forma: mão livre","freehand"),("Linha reta","line"),
                           ("Retângulo preenchido","rectangle"),("Círculo / elipse preenchida","ellipse"),("Selecionar por cor","color")):
            box.addItem(label,key)
        box.setAccessibleName("Forma da seleção")
        box.currentIndexChanged.connect(self._mask_mode_changed)
        return box

    def _mask_mode_changed(self, *_args):
        mode = self.mask_mode.currentIndex()
        cloning = self.filter.currentText() == "Pincel de clonagem" and not self.protect_mode.currentIndex()
        self.after.set_clone_mode(cloning)
        if hasattr(self, "clone_hint"):
            self._update_clone_hint()
        if hasattr(self, "_undo_shortcut"):
            self._update_mask_history_buttons()
        if hasattr(self,'color_panel'):
            color_active = not cloning and (self.protect_shape.currentData() == 'color' if self.protect_mode.currentIndex() else mode in (1,2) and self.mask_shape.currentData() == 'color')
            self.color_panel.setVisible(color_active)
            self.color_panel.setEnabled(self._worker is None and self._session is not None)
        if cloning:
            self.after.set_selection_shape('freehand')
            self.after.set_brush(self.clone_width.value())
            self.after.set_mask_editing(self._worker is None and self._session is not None)
            return
        if self.protect_mode.currentIndex():
            self.after.set_selection_shape(self.protect_shape.currentData())
            self.after.set_brush(self.protect_width.value())
            self.after.set_mask_editing(self._worker is None and self._session is not None)
            return
        self.mask_shape.setEnabled(mode in (1,2) and self._worker is None)
        self.after.set_selection_shape('freehand' if mode in (3,4) else self.mask_shape.currentData())
        self.after.set_brush(self.brush_width.value(), horizontal=mode in (3,4))
        self.after.set_mask_editing(mode != 0 and self._worker is None and self._session is not None)

    def _reference_target_changed(self, *_args):
        self.after.finish_stroke()
        self._invalidate_pending()
        self._select_mask_history('_reference' if self.mask_target.currentIndex() else '_mask')

    def _damage_mode_changed(self, *_args):
        self.after.finish_stroke()
        if self.mask_mode.currentIndex():
            self.protect_mode.setCurrentIndex(0)
        self._mask_mode_changed()
        if self.mask_mode.currentIndex():
            self._select_mask_history("_reference" if self.filter.currentText() == "Equilíbrio de branco" or (self.filter.currentText() == "Manchas cromáticas" and self.mask_target.currentIndex() == 1) else "_mask")

    def _protection_mode_changed(self, *_args):
        self.after.finish_stroke()
        if self.protect_mode.currentIndex():
            self.clone_pick_source.setChecked(False)
            self.mask_mode.setCurrentIndex(0)
            self._invalidate_pending()
            self._select_mask_history('_protection')
        self._mask_mode_changed()

    def _history_key(self):
        return ("_mask", "_reference", "_protection")[self.mask_history_target.currentIndex()]

    def _select_mask_history(self, key):
        self.mask_history_target.setCurrentIndex(("_mask", "_reference", "_protection").index(key))
        self._update_mask_history_buttons()

    def _update_mask_history_buttons(self, *_args):
        history = self._mask_histories[self._history_key()]
        ready = (self._session is not None and self._worker is None
                 and self._stroke_target is None and self._clone_stroke is None)
        self.mask_undo.setEnabled(bool(ready and history.can_undo))
        self.mask_redo.setEnabled(bool(ready and history.can_redo))
        self.mask_history_target.setEnabled(bool(ready))
        shortcut_history = self._session if self.after.clone_mode else history
        self._undo_shortcut.setEnabled(bool(ready and shortcut_history.can_undo))
        self._redo_shortcut.setEnabled(bool(ready and shortcut_history.can_redo))
        self.mask_undo.setToolTip("" if self.after.clone_mode else "Ctrl+Z")
        self.mask_redo.setToolTip("" if self.after.clone_mode else "Ctrl+Y")

    def _navigate_edit_history(self, redo):
        if self.after.clone_mode:
            (self._redo if redo else self._undo)()
        else:
            self._navigate_mask_history(redo)

    def _finish_mask_stroke(self):
        if self._clone_stroke is not None:
            self._finish_clone()
        key = self._stroke_target
        self._stroke_target = None
        if key is not None:
            self._mask_histories[key].finish(getattr(self, key))
            self._render_mask()
        self._update_mask_history_buttons()

    def _navigate_mask_history(self, redo):
        if self._session is None or self._worker is not None or self._stroke_target is not None:
            return
        key = self._history_key()
        history = self._mask_histories[key]
        if not (history.can_redo if redo else history.can_undo):
            return
        candidate = (history.redo if redo else history.undo)(getattr(self, key))
        # Keep damage and reference disjoint, including after independent undo.
        other = self._reference if key == "_mask" else self._mask if key == "_reference" else None
        if candidate is not None and other is not None and (candidate & other).any():
            # Reverse the navigation rather than silently changing its snapshot.
            (history.undo if redo else history.redo)(candidate)
            self.status.setText("A seleção recuperada se sobrepõe à outra máscara. Ajuste-a primeiro.")
            self._update_mask_history_buttons()
            return
        setattr(self, key, candidate)
        self._invalidate_pending()
        self._render_mask()
        self._update_mask_history_buttons()
        self.status.setText("Máscara refeita." if redo else "Máscara desfeita.")

    def _replace_mask(self, key, value):
        self.after.finish_stroke()
        history = self._mask_histories[key]
        history.begin(getattr(self, key))
        setattr(self, key, value)
        history.finish(value)
        self._select_mask_history(key)

    def _clear_mask_undoable(self):
        key = "_reference" if self.filter.currentText() == "Equilíbrio de branco" or (
            self.filter.currentText() == "Manchas cromáticas" and self.mask_target.currentIndex() == 1) else "_mask"
        self._replace_mask(key, None)
        self._invalidate_pending()
        self._render_mask()

    def _clear_protection(self):
        self._replace_mask("_protection", None)
        self._invalidate_pending()
        self._render_mask()

    def _clear_mask(self):
        self.after.finish_stroke()
        self._mask_histories['_mask'].reset()
        self._mask_histories['_reference'].reset()
        self._mask = None
        self._reference = None
        self.mask_mode.setCurrentIndex(0)
        self.after.set_mask_editing(False)
        self.protect_mode.setCurrentIndex(0)
        self._invalidate_pending()
        self._render_mask()
        self._update_mask_history_buttons()

    def _render_mask(self, *_args):
        self._mask_render_timer.stop()
        pending = self._session is not None and self._session.pending is not None
        self.after.set_clone_area_visible(self.clone_show_area.isChecked() and not pending)
        damage = None if pending else self._mask
        reference = None if pending else self._reference
        if (not pending and self.filter.currentText() == REGIONAL_FILTER
                and self.regional_method.currentData() != "spectral"
                and self._regional_mask_cache is not None):
            damage = self._regional_mask_cache[3]
            reference = None
        protection = self._protection if self.protect_show.isChecked() else None
        if all(item is None for item in (damage, reference, protection)):
            self.after.show_mask()
        else:
            self.after.show_mask(array_to_image(reference_overlay(damage, reference, protection)))
        percent = 100*self._mask.mean() if self._mask is not None else 0
        count = int(self._reference.sum()) if self._reference is not None else 0
        protected = 100*self._protection.mean() if self._protection is not None else 0
        self.mask_count.setText(f"Tratamento: {percent:.2f}% | Ref.: {count} px")
        self.protect_count.setText(f"Protegido: {protected:.2f}%")

    def _reset_clone_source(self):
        self.after.clone_source = None
        self.after.set_clone_offset(None)
        self.clone_pick_source.setChecked(False)
        self._update_clone_hint()

    def _update_clone_hint(self):
        if self.protect_mode.currentIndex():
            hint = "Desative a edição da proteção para voltar a clonar."
        elif self.clone_pick_source.isChecked() or self.after.clone_source is None:
            hint = "Clique na origem na prévia. Depois, pinte sobre a área a corrigir."
        else:
            x, y = self.after.clone_source
            hint = f"Origem ({x}, {y}). Clique com o botão direito na prévia para trocá-la."
        self.clone_hint.setText(hint)
        self.after.viewport().update()

    def _pick_clone_source(self, enabled):
        if enabled:
            self.after.finish_stroke()
            self.protect_mode.setCurrentIndex(0)
        self.after.picking_clone_source = enabled
        self.clone_pick_source.setText("Cancelar seleção" if enabled else "Selecionar origem")
        self._update_clone_hint()

    def _select_clone_source(self, x, y):
        if self._worker is not None or self._session is None or not self.after.clone_mode:
            return
        self.after.clone_source = (int(x), int(y))
        self.clone_pick_source.setChecked(False)
        self._update_clone_hint()
        self.status.setText("Origem selecionada. Pinte sobre a área a corrigir na prévia.")

    def _begin_clone(self, x, y):
        if self.after.clone_source is None:
            return
        self._invalidate_pending()
        self._clone_stroke = CloneStroke(
            self._session.current, self.after.clone_source, (x, y),
            width=self.clone_width.value(), opacity=self.clone_opacity.value(),
            hardness=self.clone_hardness.value(), protected_mask=self._protection,
        )
        self.after.set_clone_offset(self._clone_stroke.offset)
        self._clone_preview_timer.start()
        self._update_history_buttons()

    def _render_clone_preview(self):
        if self._clone_stroke is not None:
            self.after.replace_image(array_to_image(self._clone_stroke.result))

    def _refresh_clone_highlight(self):
        import numpy as np

        self.after.set_clone_area()
        if (self._session is None or self.filter.currentText() != "Pincel de clonagem"
                or not self.clone_show_area.isChecked() or not self._session.can_undo
                or self._session.history[-1][0] != "Pincel de clonagem"):
            return
        changed = np.any(self._session.current != self._session.previous, axis=2)
        rows = np.flatnonzero(changed.any(axis=1))
        cols = np.flatnonzero(changed.any(axis=0))
        if rows.size:
            x, y = int(cols[0]), int(rows[0])
            region = changed[y:rows[-1] + 1, x:cols[-1] + 1]
            overlay = np.zeros((*region.shape, 4), dtype=np.uint8)
            overlay[region] = (0, 229, 255, 112)
            self.after.set_clone_area(array_to_image(overlay), x, y)
        self.after.set_clone_area_visible(self._session.pending is None)

    def _finish_clone(self):
        import numpy as np

        if self._clone_preview_timer.isActive():
            self._clone_preview_timer.stop()
            self._render_clone_preview()
        stroke, self._clone_stroke = self._clone_stroke, None
        self.after.set_clone_offset(None)
        if not np.array_equal(stroke.base, stroke.result):
            source_x, source_y = self.after.clone_source
            self._session.stage(stroke.result, "Pincel de clonagem", {
                "width": stroke.width, "opacity": stroke.opacity,
                "hardness": self.clone_hardness.value(),
                "source_x": source_x, "source_y": source_y,
            })
            self._session.apply()
            self._refresh_clone_highlight()
            self.preview_origin.setText("Pincel de clonagem — traçado aplicado")
            self.metrics.setText("Use Ctrl+Z para desfazer o traçado.")
            self.status.setText("Traçado aplicado. Use Salvar como... para exportar a imagem.")
        else:
            self.status.setText("O traçado não alterou pixels.")
        self._render_mask()
        self._update_history_buttons()

    def _edit_color_sample(self, x, y):
        if self._session is None or self._worker is not None or self.after.clone_mode:
            return
        import numpy as np
        mode = self.mask_mode.currentIndex()
        protection = self.protect_mode.currentIndex()
        name = self.filter.currentText()
        if protection and self.protect_shape.currentData() == "color":
            key, erase = "_protection", protection == 2
        elif not protection and mode in (1,2) and name in MASK_FILTERS and self.mask_shape.currentData() == "color":
            key = "_reference" if name == "Equilíbrio de branco" or (
                name == "Manchas cromáticas" and self.mask_target.currentIndex() == 1) else "_mask"
            erase = mode == 2
        else:
            return
        # Sample the applied image, never the tinted mask overlay.
        if self._session.pending is not None:
            self.status.setText("Descarte ou aplique a prévia antes de amostrar uma cor.")
            return
        source = self._session.current
        try:
            selection = select_color(source,x,y,tolerance=self.color_tolerance.value(),
                                     radius=self.color_radius.value(),
                                     connected=self.color_connected.currentData())
            current = getattr(self,key)
            other = self._reference if key == "_mask" else self._mask if key == "_reference" else None
            if not erase and key == "_mask" and self._protection is not None:
                other = self._protection if other is None else other | self._protection
            updated = merge_selection(current,selection,erase=erase,excluded=other if not erase else None)
        except ValueError as exc:
            self.status.setText(str(exc))
            return
        changed = int(np.count_nonzero(updated)) if current is None else int(np.count_nonzero(updated != current))
        rgb = tuple(int(v) for v in source[int(y),int(x),:3])
        self.color_info.setText(f"RGB {rgb} | encontrados: {int(selection.sum())} px | alterados na máscara: {changed} px")
        if not changed:
            self.status.setText("Nenhum pixel adicional alterado na máscara.")
            return
        self._replace_mask(key,updated)
        self._invalidate_pending()
        self._render_mask()
        self._update_mask_history_buttons()
        self.status.setText("Seleção por cor registrada. Ctrl+Z para desfazer.")

    def _edit_mask_shape(self, x0, y0, x1, y1, shape):
        if self._session is None or self._worker is not None or self.after.clone_mode:
            return
        import numpy as np
        mode = self.mask_mode.currentIndex()
        protection = self.protect_mode.currentIndex()
        name = self.filter.currentText()
        if protection:
            key, width, erase = "_protection", self.protect_width.value(), protection == 2
        elif mode in (1,2) and name in MASK_FILTERS:
            key = "_reference" if name == "Equilíbrio de branco" or (
                name == "Manchas cromáticas" and self.mask_target.currentIndex() == 1) else "_mask"
            width, erase = self.brush_width.value(), mode == 2
        else:
            return
        current = getattr(self,key)
        selected = current.copy() if current is not None else np.zeros(self._source.shape[:2],dtype=bool)
        edit_shape(selected,(x0,y0),(x1,y1),shape=shape,width=width,erase=erase)
        other = self._reference if key == "_mask" else self._mask if key == "_reference" else None
        if other is not None:
            selected &= ~other
        if (current is None and not selected.any()) or (current is not None and np.array_equal(current,selected)):
            return
        self._replace_mask(key,selected)
        self._invalidate_pending()
        self._render_mask()
        self._update_mask_history_buttons()

    def _edit_mask_point(self, x, y):
        if self._session is None or self._worker is not None:
            return
        if self.after.clone_mode:
            self._begin_clone(x,y)
            return
        name = self.filter.currentText()
        if self.protect_mode.currentIndex():
            key = "_protection"
        elif self.mask_mode.currentIndex() and name in MASK_FILTERS:
            key = "_reference" if name == "Equilíbrio de branco" or (
                name == "Manchas cromáticas" and self.mask_target.currentIndex() == 1) else "_mask"
        else:
            return
        self._stroke_target = key
        self._mask_histories[key].begin(getattr(self, key))
        self._select_mask_history(key)
        self._edit_mask_segment(x, y, x, y)

    def _edit_mask_segment(self, x0, y0, x1, y1):
        if self._clone_stroke is not None:
            if self._clone_stroke.last != (int(x0),int(y0)):
                self._clone_stroke.break_segment()
                self._clone_stroke.add_point((x0,y0))
            self._clone_stroke.add_point((x1,y1))
            if not self._clone_preview_timer.isActive():
                self._clone_preview_timer.start()
            return
        if self._session is None or self._worker is not None or self._stroke_target is None:
            return
        import numpy as np
        protection_mode = self.protect_mode.currentIndex()
        mode = self.mask_mode.currentIndex()
        name = self.filter.currentText()
        if not protection_mode and (not mode or name not in MASK_FILTERS):
            return
        self._invalidate_pending()
        if protection_mode and self._stroke_target == '_protection':
            if self._protection is None:
                self._protection = np.zeros(self._source.shape[:2], dtype=bool)
            edit_stroke(self._protection, (x0,y0), (x1,y1),
                        width=self.protect_width.value(), erase=protection_mode==2)
        else:
            is_reference = name == "Equilíbrio de branco" or (
                name == "Manchas cromáticas" and self.mask_target.currentIndex() == 1)
            attr = "_reference" if is_reference else "_mask"
            if attr != self._stroke_target:
                return
            other = "_mask" if is_reference else "_reference"
            if getattr(self, attr) is None:
                setattr(self, attr, np.zeros(self._source.shape[:2], dtype=bool))
            selected = getattr(self, attr)
            edit_stroke(selected, (x0,y0), (x1,y1), width=self.brush_width.value(),
                        erase=mode in (2,4), horizontal=mode in (3,4))
            if getattr(self, other) is not None:
                selected &= ~getattr(self, other)
        if not self._mask_render_timer.isActive():
            self._mask_render_timer.start(40)

    def _detect_mask(self):
        if self._session is None or self._worker is not None:
            return
        self._invalidate_pending()
        name = self.filter.currentText()
        detector = restoration.detect_dust if name == "Poeira e partículas" else restoration.detect_scratches
        source = self._session.current[:, :, :3]
        threshold = self.mask_threshold.value()
        self._start(lambda: detector(source, threshold=threshold), self._mask_detected)

    def _mask_detected(self, mask):
        self._replace_mask('_mask', mask)
        self._render_mask()
        self.status.setText("Revise os pontos vermelhos, marque ou apague danos antes de gerar a prévia.")

    def _toggle_live_preview(self, enabled):
        if enabled:
            self._parameter_changed()
        else:
            if self._preview_requests.queued or self._live_worker:
                self._invalidate_pending()
            else:
                self._preview_timer.stop()

    def _parameter_changed(self, *_args):
        if self._session is None:
            return
        if self.filter.currentText() == REGIONAL_FILTER:
            self._invalidate_pending(keep_regional=True)
            return
        if not self.live_preview.isChecked() or (self._worker is not None and not self._live_worker):
            self._invalidate_pending()
            return
        self._clear_ai_cache()
        self._preview_requests.invalidate()
        self._preview_stale = self._preview_stale or self._session.pending is not None
        self._session.discard()
        self.preview_origin.setText("Prévia convencional em atualização…")
        self._preview_requests.request()
        self._preview_timer.start()
        self.metrics.setText("Prévia em atualização — os tratamentos aplicados permanecem intactos.")
        self._update_history_buttons()

    def _run_live_preview(self):
        if not self._preview_requests.queued or self._worker is not None:
            return
        if not self.live_preview.isChecked() or self._session is None or self.filter.currentText() not in FILTERS:
            self._preview_requests.invalidate()
            self._update_history_buttons()
            return
        if self._stroke_target is not None or self._clone_stroke is not None:
            self._preview_timer.start()
            return
        self._preview(automatic=True)

    def _invalidate_pending(self, *_args, keep_regional=False, keep_regional_mask=True):
        self._regional_comparison = None
        had_regional_mask = self._regional_mask_cache is not None
        if not keep_regional:
            self._clear_regional_diagnosis()
        elif not keep_regional_mask:
            self._clear_regional_mask()
        self._clear_ai_cache()
        self.preview_origin.setText("Sem prévia ativa")
        self._preview_timer.stop()
        self._preview_requests.invalidate()
        if self._session is not None and (self._session.pending is not None or self._preview_stale):
            self._preview_stale = False
            self._session.discard()
            self.after.replace_image(array_to_image(self._session.current))
            self.metrics.setText("Prévia descartada — gere uma nova prévia.")
            if self._mask is not None or self._reference is not None or had_regional_mask:
                self._render_mask()
        elif had_regional_mask:
            self._render_mask()
        if hasattr(self, "apply_button"):
            self._update_history_buttons()

    def _update_history_buttons(self):
        ready = self._session is not None and self._worker is None and self._clone_stroke is None
        fresh = ready and not self._preview_requests.queued
        cloning = self.filter.currentText() == 'Pincel de clonagem'
        regional = self.filter.currentText() == REGIONAL_FILTER
        self.regional_panel.setEnabled(bool(ready))
        self.regional_candidates.setEnabled(bool(ready and self._regional_data))
        candidate = self.regional_candidates.currentData() is not None
        method = self.regional_method.currentData()
        contextual = method in ("contextual","hybrid")
        residual = method == "residual"
        profile = method in ("profile_remaining","profile_full")
        self.regional_profile_analyze.setEnabled(bool(ready and regional and candidate and profile and self._stroke_target is None))
        self.regional_profile_review.setEnabled(bool(ready and regional and profile and self._regional_profile_cache is not None and self._stroke_target is None))
        self.regional_residual_analyze.setEnabled(bool(ready and candidate and residual and self._stroke_target is None))
        self.regional_residual_map.setEnabled(bool(ready and residual and self._regional_residual_cache is not None and self._stroke_target is None))
        self.regional_residual_refine.setEnabled(bool(regional and residual and ready and self._stroke_target is None))
        self.regional_residual_compare.setEnabled(bool(regional and residual and fresh and self._stroke_target is None and self._comparison_ready()))
        self.regional_mask_button.setEnabled(bool(ready and candidate and contextual and self._stroke_target is None))
        self.regional_mix.setEnabled(self.regional_method.currentData() == "hybrid")
        mask_ready = self._regional_mask_cache is not None
        residual_ready = not residual or (self._regional_residual_reviewed and self._residual_eligible_count()>0)
        self.preview.setEnabled(bool(ready and not cloning and (not regional or (candidate and (not contextual or mask_ready) and residual_ready and (not profile or self._profile_ready()) and self._stroke_target is None))))
        self.preview.setVisible(not cloning)
        neural_pending = self._session is not None and self._session.pending is not None and self._session.pending[2].get("source") == "ai_local"
        self.apply_button.setVisible(not cloning or neural_pending)
        self.reset.setVisible(not cloning or neural_pending)
        self.reset.setEnabled(bool(ready and (not cloning or neural_pending)))
        self.apply_button.setEnabled(bool(fresh and self._session.pending is not None))
        self.ai_intensity_panel.setEnabled(bool(fresh and neural_pending and self._ai_cache is not None))
        self.harmony_panel.setEnabled(bool(fresh and neural_pending and self._ai_cache is not None))
        self.undo_button.setEnabled(bool(ready and self._session.can_undo))
        self.redo_button.setEnabled(bool(ready and self._session.can_redo))
        self.history_button.setEnabled(bool(ready))
        self.original_button.setEnabled(bool(ready))
        self.save_button.setEnabled(bool(fresh))
        self.project_save.setEnabled(bool(fresh))
        self.histogram_button.setEnabled(bool(fresh))
        self.project_open.setEnabled(self._worker is None and self._clone_stroke is None)
        self.filter.setEnabled(self._worker is None and self._clone_stroke is None)
        self.navigator.setEnabled(self._worker is None and self._clone_stroke is None)
        self.ai_overview_button.setEnabled(bool(fresh))
        self.ai_cancel_button.setVisible(self._ai_runner is not None)
        self.ai_cancel_button.setEnabled(self._ai_runner is not None)
        self.defaults_button.setEnabled(bool(ready or self._live_worker))
        self.live_preview.setVisible(not cloning and not regional)
        self.live_preview.setEnabled(bool(ready or self._live_worker))
        self.clone_panel.setEnabled(bool(ready))
        self.clone_show_area.setVisible(cloning)
        self.clone_show_area.setEnabled(bool(ready))
        self.protection_panel.setEnabled(bool(ready))
        self._update_mask_history_buttons()

    def _start(self, operation, callback, *, live=False):
        self._live_worker = live
        self.preview.setEnabled(False)
        self.reset.setEnabled(False)
        self.filter.setEnabled(False)
        self.before.set_measurement(False)
        self.before.clear_guides()
        self.fft_panel.setEnabled(False)
        self.mask_panel.setEnabled(False)
        self.protection_panel.setEnabled(False)
        self.color_panel.setEnabled(False)
        self.clone_panel.setEnabled(False)
        self.after.set_mask_editing(False)
        for field in self._fields.values():
            field.setEnabled(live)
        for slider in self._field_sliders.values():
            slider.setEnabled(live)
        self.status.setText("Processando…")
        self._worker = _RestorationWorker(operation, self)
        self._worker.ready.connect(callback)
        self._worker.failed.connect(self._worker_failed)
        self._worker.finished.connect(self._finished)
        self._update_history_buttons()
        self._worker.start()

    def _worker_failed(self, error):
        if self._live_worker and self._preview_requests.queued:
            return
        if self._preview_stale:
            self._invalidate_pending()
        if self._ai_runner is not None:
            self._hide_ai_progress()
            cancelled = self._ai_cancel_requested or error.startswith("JobCancelled:")
            if self._ai_trace is not None:
                self._ai_trace.mark("cancelled" if cancelled else "failed", detail=error.split(":",1)[0])
            self.preview_origin.setText("IA LOCAL — cancelada" if cancelled else "IA LOCAL — execução não concluída; nenhuma prévia neural aceita")
        self.status.setText(error)

    def _finished(self):
        worker, self._worker = self._worker, None
        if self._ai_runner is not None:
            self._hide_ai_progress()
            if self._upscale_result is None and self._ai_trace is not None and self._ai_trace.snapshot()[0] not in TERMINAL:
                self._ai_trace.mark('failed', detail='MissingTerminalResult')
                self.preview_origin.setText('IA LOCAL — execução encerrada sem prévia confirmada')
        self._ai_runner = None
        self._live_worker = False
        worker.deleteLater()
        self.filter.setEnabled(True)
        self.fft_panel.setEnabled(self._source is not None)
        self.mask_panel.setEnabled(self._source is not None)
        self.protection_panel.setEnabled(self._source is not None)
        self._mask_mode_changed()
        for field in self._fields.values():
            field.setEnabled(self._source is not None)
        for slider in self._field_sliders.values():
            slider.setEnabled(self._source is not None)
        self.preview.setEnabled(self._source is not None)
        self.reset.setEnabled(self._source is not None)
        self._update_history_buttons()
        if self._preview_requests.queued and not self._preview_timer.isActive():
            self._preview_timer.start(0)
        if self._upscale_result is not None:
            self._open_upscale_result()

    def _loaded(self, source):
        self._session = RestorationSession(source)
        self._source = self._session.original
        self._syncing = True
        try:
            self.before.set_image(array_to_image(source))
            self.after.set_image(array_to_image(source))
            self.after.match_view(self.before)
        finally:
            self._syncing = False
        self._build_fields(self.filter.currentText())
        self.status.setText(f"{source.shape[1]} × {source.shape[0]} px — escolha um filtro.")

    def _preview(self, checked=False, *, automatic=False):
        if self._source is None or self._worker is not None or self.filter.currentText() not in FILTERS:
            return
        if self.filter.currentText() == REGIONAL_FILTER:
            if not automatic:
                self._preview_regional()
            return
        self._clear_ai_cache()
        function = getattr(restoration, FILTERS[self.filter.currentText()][0])
        params = {key: field.value() for key, field in self._fields.items()}
        self._preview_timer.stop()
        self._preview_requests.invalidate()
        self._preview_stale = self._preview_stale or self._session.pending is not None
        self._session.discard()
        name = self.filter.currentText()
        source = self._session.current
        history_params = dict(params)
        protection = self._protection.copy() if self._protection is not None else None
        if protection is not None:
            history_params['pixels_protegidos'] = int(protection.sum())
        if name in REFERENCE_FILTERS:
            try:
                selections = prepare_reference_masks(source, self._mask, self._reference,
                    localized=name == "Manchas cromáticas")
            except ValueError as exc:
                self._preview_unavailable(str(exc))
                return
            if protection is not None and 'mask' in selections:
                selections['mask'] &= ~protection
                if selections['mask'].sum() < 16:
                    self._preview_unavailable('Selecione pelo menos 16 pixels não protegidos da mancha.')
                    return
            params.update(selections)
            history_params["pixels_referencia"] = int(selections["reference_mask"].sum())
            if "mask" in selections:
                history_params["pixels_marcados"] = int(selections["mask"].sum())
            self.after.show_mask()
            self.mask_mode.setCurrentIndex(0)
        elif name in DAMAGE_FILTERS:
            if self._mask is None or not self._mask.any():
                self._preview_unavailable("Marque ou detecte danos antes de gerar a prévia.")
                return
            mask = self._mask.copy()
            if source.shape[2] == 4:
                mask &= source[:,:,3] > 0
            if protection is not None:
                mask &= ~protection
            if not mask.any():
                self._preview_unavailable('Nenhum pixel disponível para reparar.')
                return
            if mask.mean() > 0.10:
                self._preview_unavailable("Máscara acima de 10%. Reduza a seleção.")
                return
            history_params["pixels_marcados"] = int(mask.sum())
            params["mask"] = mask
            self.after.show_mask()
            self.mask_mode.setCurrentIndex(0)
        if name in OPTIONAL_MASK_FILTERS:
            if self._mask is not None and self._mask.any():
                mask = self._mask.copy()
                if source.shape[2] == 4:
                    mask &= source[:,:,3] > 0
                if protection is not None:
                    mask &= ~protection
                if not mask.any():
                    self._preview_unavailable("Nenhum pixel disponível para o filtro.")
                    return
                params["mask"] = mask
                history_params["pixels_marcados"] = int(mask.sum())
            self.mask_mode.setCurrentIndex(0)
        self.protect_mode.setCurrentIndex(0)
        self._mask_render_timer.stop()
        self.after.show_mask()
        revision = self._preview_requests.take()
        original = self._source
        def operation():
            result = apply_preview_filter(source, function, params)
            result = preserve_protected(source, result, protection)
            return result, preview_difference(original, result), name, history_params
        def receive(payload):
            if self._preview_requests.accepts(revision):
                self._show_result(payload)
        self._start(operation, receive, live=self.live_preview.isChecked())

    def _preview_unavailable(self, message):
        self._invalidate_pending()
        self._render_mask()
        self.status.setText(message)

    def _show_result(self, payload):
        self._preview_stale = False
        result, metrics, name, params = payload
        self._session.stage(result, name, params)
        self.after.replace_image(array_to_image(result))
        self._render_mask()
        self.metrics.setText(f"Pixels visíveis alterados: {metrics['changed_percent']:.2f}% | Diferença RGB média: {metrics['mean']:.2f}/255 | Máxima: {metrics['maximum']}/255")
        self._describe_preview(name, params)
        self.status.setText("Prévia pronta. Compare antes de clicar em Aplicar filtro.")

    def _describe_preview(self, name, params):
        if name == REGIONAL_FILTER and params.get("band_method") == "residual":
            text = (f"PRÉVIA — Refinamento residual | período {params['period']:.2f} px | "
                    f"intensidade {params['strength_percent']}% | regiões "
                    f"{params['band_regions']}/{params['band_total_regions']} | "
                    f"pixels alterados {params['changed_pixels']}")
            for name,label in (("luma","Luminosidade"),("red_green","R−G"),("blue_green","B−G")):
                key = f"residual_{name}_"
                if key+"before_rms" in params:
                    text += f"\n{label}: RMS {params[key+'before_rms']:.2f} → {params[key+'after_rms']:.2f}"
                    reduction = params.get(key+"reduction_percent")
                    if reduction is not None:
                        text += f" | redução {reduction:.1f}%" if reduction>=0 else f" | aumento {-reduction:.1f}% — revise"
            if params.get("refine_persistent"):
                status = params.get("refinement_status")
                labels = {"accepted":"aceita", "no_targets":"sem alvos elegíveis",
                          "no_changes":"sem alteração adicional",
                          "rejected_by_measurement":"rejeitada pela medição RMS",
                          "rejected_by_shift_limit":"rejeitada pelo limite de deslocamento"}
                text += f"\nSegunda passagem: {labels.get(status,'não concluída')}"
                if status == "accepted":
                    text += f" | pixels adicionais alterados: {params['refinement_additional_changed_pixels']}"
                else:
                    text += " — mantida a primeira passagem."
            self.preview_origin.setText(text)
        elif name == REGIONAL_FILTER and params.get("band_method") in ("profile_remaining","profile_full"):
            label = "Perfil complementar" if params["band_method"]=="profile_remaining" else "Perfil completo"
            lines = [f"PRÉVIA — {label} | período {params['period']:.2f} px | intensidade {params['strength_percent']}% | "
                     f"regiões {params['band_regions']}/{params.get('band_total_regions','—')} | pixels alterados {params['changed_pixels']}"]
            if "profile_max_shift" in params:
                lines.append(f"Deslocamento máximo aplicado: {params['max_applied_shift']}/{params['profile_max_shift']} níveis RGB | "
                             f"Pixels limitados pelo teto: {params['profile_shift_limited_pixels']}")
            for key,label in (("luma","Luminosidade"),("red_green","R−G"),("blue_green","B−G")):
                prefix = f"profile_{key}_"
                if prefix+"before" not in params:
                    continue
                parts = []
                for component,title in (("full","Completo"),("remaining","Complementar")):
                    a,b = params.get(prefix+component+"_before"),params.get(prefix+component+"_after")
                    if a is not None and b is not None:
                        parts.append(f"{title} {a:.2f} → {b:.2f}")
                if not parts:  # previews from older saved projects
                    parts.append(f"RMS {params[prefix+'before']:.2f} → {params[prefix+'after']:.2f}")
                lines.append(f"{label}: RMS " + " | ".join(parts))
            self.preview_origin.setText("\n".join(lines))
            self.preview_origin.updateGeometry()
            self.preview_origin.update()
        elif name == REGIONAL_FILTER and "band_before_rms" in params:
            reduction = params.get("band_reduction_percent")
            text = f"PRÉVIA — {name} | período {params['period']:.2f} px | intensidade {params['strength_percent']}%"
            text += f"\nAmplitude RMS: {params['band_before_rms']:.2f} → {params['band_after_rms']:.2f} | regiões {params['band_regions']}/{params['band_total_regions']}"
            if isinstance(reduction,(int,float)):
                text += f" | redução do padrão: {reduction:.1f}%" if reduction >= 0 else f" | aumento do padrão: {-reduction:.1f}% — revise"
            else:
                text += " | redução indeterminada"
            if params.get("band_method") in ("contextual","hybrid"):
                method = "Contextual" if params["band_method"] == "contextual" else "Híbrido"
                text += f"\n{method} | reconstrução {params['context_percent']}% | pixels reconstruídos {params['reconstructed_pixels']} | sem contexto {params['skipped_context_pixels']}"
            self.preview_origin.setText(text)
        elif params.get("source") == "ai_local":
            changed = params.get("effective_changed_percent")
            device = str(params.get("device", "não registrado")).upper()
            text = f"IA LOCAL — {name} | {device}"
            if params.get("model") == "lama":
                text += f" | máscara {params['masked_pixels']} px | recorte {params['crop_width']} × {params['crop_height']} px"
            else:
                variant = KANDINSKY_VARIANTS.get(params.get("variant"))
                if variant:
                    text += f" | {variant}"
                text += f" | criatividade {params.get('creativity', '—')}"
            if "intensity" in params:
                text += f" | intensidade {params['intensity']}%"
            if params.get('harmony_strength',0):
                text += f" | harmonização {params['harmony_strength']}% ({params['harmonized_regions']} regiões, {params['harmonization_skipped']} ignoradas)"
            if isinstance(changed, (int,float)):
                text += (f"\nCarregamento: {params['load_seconds']:.2f} s | "
                         f"Inferência: {params['inference_seconds']:.2f} s | "
                         f"Total: {params['elapsed_seconds']:.2f} s"
                         f"\nModelo: {params['model_changed_percent']:.2f}% | "
                         f"Prévia efetiva: {changed:.2f}% dos pixels visíveis | "
                         f"Δ RGB médio: {params['effective_mean']:.4f}/255")
                if changed == 0:
                    text += " — nenhuma alteração visível em relação à entrada."
            self.preview_origin.setText(text)
        else:
            self.preview_origin.setText(f"PRÉVIA — {name}")

    def _display_current(self, message):
        if self.filter.currentText() == "Pincel de clonagem":
            self._invalidate_pending()
            self._refresh_clone_highlight()
            self._render_mask()
        else:
            self._clear_mask()
            self._reset_clone_source()
            self._mask_mode_changed()
        self.preview_origin.setText("Estado aplicado — sem prévia ativa")
        self.after.replace_image(array_to_image(self._session.current))
        self.metrics.setText("Estado aplicado em memória — métricas serão recalculadas na próxima prévia.")
        self.status.setText(message)
        self._update_history_buttons()

    def _apply(self):
        if self._session is not None and self._worker is None and not self._preview_requests.queued and self._session.apply():
            self._display_current("Filtro aplicado em memória. O próximo filtro parte deste resultado.")

    def _undo(self):
        if self._session is not None and self._worker is None:
            self._session.undo()
            self._display_current("Tratamento desfeito.")

    def _redo(self):
        if self._session is not None and self._worker is None:
            self._session.redo()
            self._display_current("Tratamento refeito.")

    def _original(self):
        if self._session is not None and self._worker is None:
            from PySide6.QtWidgets import QMessageBox
            if QMessageBox.question(self, "Voltar ao original", "Descartar todos os tratamentos desta sessão?") != QMessageBox.StandardButton.Yes:
                return
            self._session.reset()
            self._display_current("Original restaurado. Histórico descartado.")

    def _history(self):
        if self._session is None or self._worker is not None:
            return
        from PySide6.QtWidgets import QPlainTextEdit
        dialog = QDialog(self)
        dialog.setWindowTitle("Histórico recente de restauração")
        layout = QVBoxLayout(dialog)
        report = QPlainTextEdit()
        report.setReadOnly(True)
        report.setPlainText("\n".join(f"{i+1}. {name}: {params}" for i, (name, params) in enumerate(self._session.history)))
        layout.addWidget(report)
        button = QPushButton("Fechar")
        button.clicked.connect(dialog.accept)
        layout.addWidget(button)
        dialog.resize(620, 320)
        dialog.exec()

    def _reset(self):
        if self._session is not None and self._worker is None:
            self._invalidate_pending(keep_regional=self.filter.currentText() == REGIONAL_FILTER)
            self.after.replace_image(array_to_image(self._session.current))
            self._render_mask()
            self.status.setText("Prévia descartada. Parâmetros, máscaras e tratamentos preservados.")

    def _project_settings(self):
        return {"filter": self.filter.currentText(),
                "fields": {key: field.value() for key, field in self._fields.items()},
                "brush": self.brush_width.value(), "protect_brush": self.protect_width.value(),
                "threshold": self.mask_threshold.value(), "show_protection": self.protect_show.isChecked(),
                "target": self.mask_target.currentIndex(),
                "clone_width":self.clone_width.value(), "clone_opacity":self.clone_opacity.value(),
                "clone_hardness":self.clone_hardness.value()}

    def _project_masks(self):
        return {key: getattr(self, key) for key in KEYS}

    def _project_signature(self):
        return project_digest(self._session, self._project_masks(),
                              self._mask_histories, self._project_settings())

    def _save_project(self):
        if self._session is None or self._worker is not None:
            return
        self.after.finish_stroke()
        from PySide6.QtWidgets import QFileDialog
        name, _ = QFileDialog.getSaveFileName(self, "Salvar projeto de restauração",
            str(self._source_path.with_suffix(".archivia")), "Projeto ArchivIA (*.archivia)",
            options=QFileDialog.Option.DontConfirmOverwrite)
        if not name:
            return
        destination = Path(name)
        if not destination.suffix:
            destination = destination.with_suffix(".archivia")
        if destination.resolve() == self._source_path.resolve():
            self.status.setText("Escolha outro nome para a nova versão do projeto.")
            return
        settings = self._project_settings()
        masks = self._project_masks()
        session, histories = self._session, self._mask_histories
        def operation():
            path = save_project(destination, session, masks, histories, settings)
            return path, project_digest(session, masks, histories, settings)
        self._start(operation, self._project_saved)

    def _project_saved(self, payload):
        path, self._saved_project_digest = payload
        self.status.setText(f"Projeto salvo: {path}")

    def _open_project(self):
        if self._worker is not None:
            return
        self.after.finish_stroke()
        from PySide6.QtWidgets import QFileDialog
        name, _ = QFileDialog.getOpenFileName(self, "Abrir projeto de restauração",
            str(self._source_path.parent), "Projeto ArchivIA (*.archivia)")
        if not name or not self._can_close():
            return
        path = Path(name)
        def operation():
            return path, load_project(path)
        self._start(operation, self._project_loaded)

    def _project_loaded(self, payload):
        self._clear_ai_cache()
        path, (session, masks, histories, settings) = payload
        # Rebuild controls before restoring pending preview and masks.
        pending = session.pending
        session.pending = None
        self._session = session
        self._source = session.original
        self._source_path = path
        self._saved_digest = None
        self.file_title.setText(path.name)
        self.file_title.setToolTip(path.name)
        self.after.show_mask()
        self._syncing = True
        try:
            self.before.set_image(array_to_image(session.original))
            self.after.set_image(array_to_image(session.current))
            self.after.match_view(self.before)
        finally:
            self._syncing = False
        name = settings.get("filter")
        self.filter.setCurrentText(name if isinstance(name, str) and (name in FILTERS or name == "Pincel de clonagem") else next(iter(FILTERS)))
        self._build_fields(self.filter.currentText())
        values = settings.get("fields", {})
        if isinstance(values, dict):
            for key, field in self._fields.items():
                value = values.get(key)
                if type(value) in (int, float) and field.minimum() <= value <= field.maximum():
                    field.setValue(int(value) if isinstance(field, (QSpinBox, ChannelField)) else float(value))
        for key, field in (("brush",self.brush_width), ("protect_brush",self.protect_width), ("threshold",self.mask_threshold)):
            value = settings.get(key)
            if type(value) is int and field.minimum() <= value <= field.maximum():
                field.setValue(value)
        if type(settings.get("target")) is int and settings["target"] in (0,1):
            self.mask_target.setCurrentIndex(settings["target"])
        self.protect_show.setChecked(settings.get("show_protection") is not False)
        for key, field in (("clone_width",self.clone_width),("clone_opacity",self.clone_opacity),("clone_hardness",self.clone_hardness)):
            value = settings.get(key)
            if type(value) in (int,float) and field.minimum() <= value <= field.maximum():
                field.setValue(int(value) if isinstance(field,QSpinBox) else float(value))
        for key in KEYS:
            setattr(self, key, masks[key])
        self._mask_histories = histories
        session.pending = pending
        self._refresh_clone_highlight()
        self.after.replace_image(array_to_image(self._visible_result()))
        self._render_mask()
        self._saved_project_digest = self._project_signature()
        if pending is not None:
            self._describe_preview(pending[1], pending[2])
            if pending[2].get("source") == "ai_local":
                self.preview_origin.setText(self.preview_origin.text() + "\nPrévia recuperada — nova inferência necessária para ajustar intensidade.")
        else:
            self.preview_origin.setText("Estado aplicado — sem prévia ativa")
        self.metrics.setText("Projeto recuperado — métricas na próxima prévia.")
        self.status.setText(f"Projeto aberto: {path.name} — histórico recuperado.")

    def _visible_result(self):
        if self._session.pending is not None:
            return self._session.pending[0]
        return self._session.current

    @staticmethod
    def _digest(array):
        import hashlib
        return hashlib.sha256(array.tobytes()).digest()

    def _save_as(self):
        if self._session is None or self._worker is not None:
            return
        from PySide6.QtWidgets import QFileDialog, QMessageBox
        from PIL import features
        filters = {"PNG (*.png)": "PNG", "JPEG (*.jpg *.jpeg)": "JPEG",
                   "TIFF (*.tif *.tiff)": "TIFF", "Bitmap (*.bmp)": "BMP"}
        if features.check("webp"):
            filters["WebP sem perdas (*.webp)"] = "WEBP"
        dialog = QFileDialog(self, "Salvar fotografia restaurada")
        dialog.setAcceptMode(QFileDialog.AcceptMode.AcceptSave)
        dialog.setNameFilters(list(filters))
        dialog.selectNameFilter("PNG (*.png)")
        dialog.setDefaultSuffix("png")
        dialog.setOption(QFileDialog.Option.DontConfirmOverwrite, True)
        dialog.setDirectory(str(self._source_path.parent))
        dialog.selectFile(self._source_path.stem + "_restaurada")
        dialog.filterSelected.connect(lambda label: dialog.setDefaultSuffix(FORMATS[filters[label]][0][1:]))
        if not dialog.exec():
            return
        destination = Path(dialog.selectedFiles()[0])
        format_ = filters[dialog.selectedNameFilter()]
        quality = 95
        if format_ == "JPEG":
            quality, ok = QInputDialog.getInt(self, "Qualidade JPEG", "Qualidade (1–100):", 95, 1, 100)
            if not ok:
                return
        result = self._visible_result()
        def operation():
            path = export_restored_image(result, destination, source=self._source_path,
                                         format=format_, quality=quality)
            return path, self._digest(result)
        self._start(operation, self._export_done)

    def _export_done(self, payload):
        path, self._saved_digest = payload
        self.status.setText(f"Imagem exportada: {path} — histórico mantido.")

    def _can_close(self):
        if self._worker is not None:
            self.status.setText("Aguarde o término do processamento antes de fechar.")
            return False
        if self._session is None:
            return True
        self.after.finish_stroke()
        if self._saved_project_digest is not None and self._project_signature() == self._saved_project_digest:
            return True
        result = self._visible_result()
        digest = self._digest(result)
        has_masks = any(mask is not None and mask.any() for mask in self._project_masks().values())
        has_history = self._session.can_undo or self._session.can_redo or any(h.can_undo or h.can_redo for h in self._mask_histories.values())
        if not has_masks and not has_history and digest in (self._saved_digest, self._digest(self._session.original)):
            return True
        from PySide6.QtWidgets import QMessageBox
        return QMessageBox.question(self, "Sessão não salva",
            "Fechar e perder as alterações, máscaras ou histórico não salvos em projeto?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No) == QMessageBox.StandardButton.Yes

    def reject(self):
        if self._can_close():
            self._preview_timer.stop()
            self._preview_requests.invalidate()
            super().reject()

    def closeEvent(self, event):
        # QDialog.closeEvent delegates to reject(), which checks unsaved changes.
        super().closeEvent(event)
