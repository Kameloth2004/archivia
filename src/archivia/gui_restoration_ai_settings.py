"""User-controlled local model paths and read-only availability display."""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QFormLayout,
    QLabel, QComboBox, QLineEdit, QPushButton, QCheckBox, QFileDialog)
from .restoration_ai import MODELS
from .restoration_ai_preferences import (ModelPreference, load_preference,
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
        form = QFormLayout()
        self.directory = QLineEdit()
        self.directory.setPlaceholderText("Pasta com os pesos e configurações")
        self.python = QLineEdit()
        self.python.setPlaceholderText("Opcional: Python do ambiente do modelo")
        for label,field,callback in (("Pasta do modelo",self.directory,self._choose_directory),
                                     ("Executável Python",self.python,self._choose_python)):
            row = QHBoxLayout()
            row.addWidget(field,1)
            button = QPushButton("Procurar...")
            button.clicked.connect(callback)
            row.addWidget(button)
            form.addRow(label,row)
        self.device = QComboBox()
        for label,key in DEVICE_LABELS:
            self.device.addItem(label,key)
        form.addRow("Dispositivo preferido",self.device)
        layout.addLayout(form)
        layout.addWidget(plain_label(
            "O dispositivo e o Python serão utilizados quando o provedor estiver disponível. "
            "Se o executável ficar vazio, a integração futura poderá utilizar o ambiente do aplicativo."))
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
        self._load()

    def _draft(self):
        return ModelPreference(self.enabled.isChecked(),self.directory.text().strip(),
                               self.python.text().strip(),self.device.currentData())

    def _load(self,*_args):
        pref = load_preference(self.model.currentData(),self.settings)
        self.enabled.setChecked(pref.enabled)
        self.directory.setText(pref.directory)
        self.python.setText(pref.python_executable)
        self.device.setCurrentIndex(max(0,self.device.findData(pref.device)))
        self._verify()

    def _choose_directory(self):
        path = QFileDialog.getExistingDirectory(self,"Pasta do modelo",self.directory.text())
        if path:
            self.directory.setText(path)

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
