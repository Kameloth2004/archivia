"""User-controlled local model paths and read-only availability display."""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QFormLayout,
    QLabel, QComboBox, QLineEdit, QPushButton, QCheckBox, QFileDialog)
from .restoration_ai import MODELS
from .restoration_ai_preferences import (KANDINSKY_VARIANTS, ModelPreference, load_preference,
    save_preference, inspect_preference)

DEVICE_LABELS = (("Automático","auto"),("GPU NVIDIA (CUDA)","cuda"),("CPU","cpu"))
TASK_LABELS = {"image_upscale":"Ampliação de resolução",
               "photo_inpainting":"Reconstrução localizada",
               "smart_cleanup":"Restauração fotográfica"}


def plain_label(text=""):
    label = QLabel(text)
    label.setTextFormat(Qt.TextFormat.PlainText)
    label.setWordWrap(True)
    return label


class RestorationAiSettings(QWidget):
    def __init__(self, settings, parent=None):
        super().__init__(parent)
        self.settings = settings
        layout = QVBoxLayout(self)
        layout.addWidget(plain_label(
            "IA fotográfica local — configure os arquivos já existentes no computador. "
            "Nenhum modelo será baixado ou executado nesta etapa."))
        self.model = QComboBox()
        for spec in MODELS:
            self.model.addItem(spec.title,spec.identifier)
        layout.addWidget(self.model)
        self.enabled = QCheckBox("Habilitar integração")
        layout.addWidget(self.enabled)
        self.form = form = QFormLayout()
        self.variant = QComboBox()
        for key, label in KANDINSKY_VARIANTS.items():
            self.variant.addItem(label, key)
        form.addRow("Variante do Kandinsky", self.variant)
        self.gguf_weights = QLineEdit()
        self.gguf_weights.setPlaceholderText("Kandinsky-ImageSR-2.0-x1-Q8_0.gguf")
        self.gguf_weights.setToolTip("A pasta do modelo continua fornecendo as configurações e o VAE.")
        self.directory = QLineEdit()
        self.directory.setPlaceholderText("Pasta com os pesos e configurações")
        self.python = QLineEdit()
        self.python.setPlaceholderText("Opcional: Python do ambiente do modelo")
        for label,field,callback in (("Pasta do modelo",self.directory,self._choose_directory),
                                     ("Arquivo GGUF",self.gguf_weights,self._choose_gguf),
                                     ("Executável Python",self.python,self._choose_python)):
            row = QHBoxLayout()
            row.addWidget(field,1)
            button = QPushButton("Procurar...")
            button.clicked.connect(callback)
            row.addWidget(button)
            form.addRow(label,row)
            if field is self.gguf_weights:
                self.gguf_row = row
        self.device = QComboBox()
        for label,key in DEVICE_LABELS:
            self.device.addItem(label,key)
        form.addRow("Dispositivo preferido",self.device)
        layout.addLayout(form)
        layout.addWidget(plain_label(
            "Se o executável ficar vazio, o modelo usará o Python do ArchivIA. Para GGUF, selecione o Python do ambiente com suporte a essa variante."))
        row = QHBoxLayout()
        self.verify = QPushButton("Verificar caminhos")
        self.verify.clicked.connect(self._verify)
        self.save = QPushButton("Salvar configuração")
        self.save.clicked.connect(self._save)
        row.addWidget(self.verify)
        row.addWidget(self.save)
        layout.addLayout(row)
        self.status = plain_label()
        layout.addWidget(self.status)
        layout.addStretch(1)
        self.model.currentIndexChanged.connect(self._load)
        self.variant.currentIndexChanged.connect(self._show_variant_controls)
        self._load()

    def _draft(self):
        kandinsky = self.model.currentData() == "kandinsky-imagesr"
        return ModelPreference(
            self.enabled.isChecked(), self.directory.text().strip(),
            self.python.text().strip(), self.device.currentData(),
            variant=self.variant.currentData() if kandinsky else "bf16",
            gguf_weights=self.gguf_weights.text().strip() if kandinsky else "",
        )

    def _load(self,*_args):
        pref = load_preference(self.model.currentData(),self.settings)
        self.enabled.setChecked(pref.enabled)
        self.directory.setText(pref.directory)
        self.python.setText(pref.python_executable)
        self.device.setCurrentIndex(max(0,self.device.findData(pref.device)))
        self.variant.setCurrentIndex(self.variant.findData(pref.variant))
        self.gguf_weights.setText(pref.gguf_weights)
        self._show_variant_controls()
        self._verify()

    def _show_variant_controls(self, *_args):
        kandinsky = self.model.currentData() == "kandinsky-imagesr"
        self.form.setRowVisible(self.variant, kandinsky)
        self.form.setRowVisible(self.gguf_row, kandinsky and self.variant.currentData() == "gguf")

    def _choose_directory(self):
        path = QFileDialog.getExistingDirectory(self,"Pasta do modelo",self.directory.text())
        if path:
            self.directory.setText(path)

    def _choose_gguf(self):
        path, _ = QFileDialog.getOpenFileName(
            self, "Transformer Kandinsky GGUF", self.gguf_weights.text() or self.directory.text(),
            "Pesos GGUF (*.gguf)",
        )
        if path:
            self.gguf_weights.setText(path)

    def _choose_python(self):
        path,_ = QFileDialog.getOpenFileName(self,"Executável Python",self.python.text(),
                                              "Todos os arquivos (*)")
        if path:
            self.python.setText(path)

    def _verify(self):
        try:
            _,reason = inspect_preference(self.model.currentData(),self._draft())
            self.status.setText(reason)
        except (ValueError,OSError) as exc:
            self.status.setText(str(exc))

    def _save(self):
        try:
            pref = self._draft()
            save_preference(self.model.currentData(),pref,self.settings)
            _,reason = inspect_preference(self.model.currentData(),pref)
            self.status.setText("Configuração salva. "+reason)
        except (ValueError,OSError) as exc:
            self.status.setText(str(exc))


class RestorationAiOverview(QWidget):
    """Availability only. No inference until real providers are registered."""
    def __init__(self,parent=None):
        super().__init__(parent)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0,0,0,0)
        layout.addWidget(plain_label(
            "Modelos locais são gerenciados em Configurações > IA fotográfica. "
            "A integração de inferência ainda está em desenvolvimento."))
        self.labels = {}
        for spec in MODELS:
            layout.addWidget(plain_label(spec.title+" — "+TASK_LABELS[spec.task]))
            status = plain_label()
            self.labels[spec.identifier] = status
            layout.addWidget(status)
        refresh = QPushButton("Atualizar disponibilidade")
        refresh.clicked.connect(self.refresh)
        layout.addWidget(refresh)
        self.refresh()

    def refresh(self):
        for spec in MODELS:
            try:
                pref = load_preference(spec.identifier)
                _,reason = inspect_preference(spec.identifier,pref)
                self.labels[spec.identifier].setText(reason)
            except (ValueError,OSError) as exc:
                self.labels[spec.identifier].setText(str(exc))
