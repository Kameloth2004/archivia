"""Live phase and timing display for local restoration models."""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QProgressBar, QVBoxLayout

from .restoration_ai_trace import STAGES


PHASES = (
    ("Preparação", ("prepare", "launch", "imports")),
    ("Modelo", ("load",)),
    ("Inferência", ("infer", "sync")),
    ("Prévia", ("save", "exit", "receive", "metrics", "blend", "render")),
)
PHASE_INDEX = {
    stage: index for index, (_, stages) in enumerate(PHASES) for stage in stages
}


def _clock(seconds):
    minutes, seconds = divmod(int(seconds), 60)
    hours, minutes = divmod(minutes, 60)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


class RestorationAiProgress(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("restorationAiProgress")
        self.setStyleSheet("""
            QFrame#restorationAiProgress {
                background: #112d40; border: 1px solid #36768b; border-radius: 5px;
            }
            QLabel#aiProgressModel { color: #f2fbff; font-weight: bold; }
            QLabel#aiProgressActivity { color: #e9f7ff; font-weight: bold; }
            QLabel[role="aiClock"] { color: #bcd4e1; }
            QLabel[role="aiPhase"] {
                background: #172737; color: #acc0ce; border: 1px solid #2b4d62;
                border-radius: 3px; padding: 2px 0;
            }
            QLabel[role="aiPhase"][phaseState="complete"] {
                background: #123f40; color: #b4ead6; border-color: #327970;
            }
            QLabel[role="aiPhase"][phaseState="current"] {
                background: #1a566b; color: #ffffff; border-color: #66d9ef;
                font-weight: bold;
            }
            QProgressBar#aiActivityIndicator {
                background: #203d54; border: none; border-radius: 2px;
            }
            QProgressBar#aiActivityIndicator::chunk {
                background: #66d9ef; border-radius: 2px;
            }
        """)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(9, 6, 9, 7)
        layout.setSpacing(5)

        self.model = QLabel()
        self.model.setObjectName("aiProgressModel")
        self.total = QLabel()
        self.activity = QLabel()
        self.activity.setObjectName("aiProgressActivity")
        self.activity.setWordWrap(True)
        self.activity_time = QLabel()
        for clock in (self.total, self.activity_time):
            clock.setProperty("role", "aiClock")
            clock.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        for label, clock in ((self.model, self.total), (self.activity, self.activity_time)):
            row = QHBoxLayout()
            row.addWidget(label, 1)
            row.addWidget(clock)
            layout.addLayout(row)

        phases_row = QHBoxLayout()
        phases_row.setSpacing(4)
        self.phase_labels = []
        for name, _ in PHASES:
            label = QLabel(name)
            label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            label.setProperty("role", "aiPhase")
            phases_row.addWidget(label, 1)
            self.phase_labels.append(label)
        layout.addLayout(phases_row)

        self.activity_indicator = QProgressBar()
        self.activity_indicator.setObjectName("aiActivityIndicator")
        self.activity_indicator.setAccessibleName("Processamento em andamento")
        self.activity_indicator.setRange(0, 0)
        self.activity_indicator.setTextVisible(False)
        self.activity_indicator.setFixedHeight(4)
        layout.addWidget(self.activity_indicator)

    def update_run(self, model, stage, elapsed, activity_elapsed):
        self.model.setText(model)
        self.total.setText(f"Total  {_clock(elapsed)}")
        self.activity.setText(STAGES[stage])
        self.activity_time.setText(f"Nesta atividade  {_clock(activity_elapsed)}")
        phase = PHASE_INDEX.get(stage)
        if phase is None:
            return
        for index, label in enumerate(self.phase_labels):
            state, description = ("complete", "Concluída") if index < phase else (
                ("current", "Em andamento") if index == phase else ("waiting", "Aguardando")
            )
            if label.property("phaseState") != state:
                label.setProperty("phaseState", state)
                label.setAccessibleDescription(description)
                label.style().unpolish(label)
                label.style().polish(label)
                label.update()
