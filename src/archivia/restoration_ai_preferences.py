"""Model configuration stored in the existing ArchivIA user settings."""
from dataclasses import dataclass
from pathlib import Path

from .restoration_ai import MODELS, ModelRegistry

DEVICES = ("auto", "cuda", "cpu")
KANDINSKY_VARIANTS = {"bf16": "BF16", "gguf": "GGUF Q8_0"}
MODEL_IDS = frozenset(model.identifier for model in MODELS)


@dataclass(frozen=True)
class ModelPreference:
    enabled: bool = False
    directory: str = ""
    python_executable: str = ""
    device: str = "auto"
    variant: str = "bf16"
    gguf_weights: str = ""


def _settings(settings):
    if settings is not None:
        return settings
    from PySide6.QtCore import QSettings
    return QSettings(QSettings.Format.IniFormat, QSettings.Scope.UserScope,
                     "ArchivIA", "Standard")


def _prefix(identifier):
    if identifier not in MODEL_IDS:
        raise ValueError("Modelo desconhecido.")
    return "restoration_ai/models/" + identifier + "/"


def load_preference(identifier, settings=None):
    prefix = _prefix(identifier)
    settings = _settings(settings)
    enabled = settings.value(prefix+"enabled", False)
    device = settings.value(prefix+"device","auto")
    variant = settings.value(prefix+"variant", "bf16") if identifier == "kandinsky-imagesr" else "bf16"
    return ModelPreference(
        enabled=enabled is True or str(enabled).lower() in ("true","1"),
        directory=str(settings.value(prefix+"directory","") or ""),
        python_executable=str(settings.value(prefix+"python_executable","") or ""),
        device=device if device in DEVICES else "auto",
        variant=variant if isinstance(variant, str) and variant in KANDINSKY_VARIANTS else "bf16",
        gguf_weights=str(settings.value(prefix+"gguf_weights", "") or "") if identifier == "kandinsky-imagesr" else "",
    )


def save_preference(identifier, preference, settings=None):
    prefix = _prefix(identifier)
    if not isinstance(preference,ModelPreference) or type(preference.enabled) is not bool:
        raise ValueError("Preferência inválida.")
    if preference.device not in DEVICES:
        raise ValueError("Dispositivo inválido.")
    if not isinstance(preference.variant, str) or preference.variant not in KANDINSKY_VARIANTS:
        raise ValueError("Variante do Kandinsky inválida.")
    if preference.variant == "gguf" and identifier != "kandinsky-imagesr":
        raise ValueError("A variante GGUF pertence ao Kandinsky.")
    if preference.enabled and preference.variant == "gguf" and not preference.gguf_weights:
        raise ValueError("Selecione o arquivo GGUF Q8_0 antes de habilitar a variante.")
    for path in (preference.directory, preference.python_executable, preference.gguf_weights):
        if not isinstance(path,str) or (path and not Path(path).is_absolute()):
            raise ValueError("Informe caminhos absolutos.")
    if preference.enabled and not preference.directory:
        raise ValueError("Informe a pasta do modelo antes de habilitá-lo.")
    settings = _settings(settings)
    keys = ("enabled", "directory", "python_executable", "device")
    if identifier == "kandinsky-imagesr":
        keys += ("variant", "gguf_weights")
    for key in keys:
        settings.setValue(prefix+key,getattr(preference,key))
    settings.sync()
    if settings.status() != settings.Status.NoError:
        raise OSError("Não foi possível salvar as preferências locais.")


def inspect_preference(identifier, preference, registry=None):
    """Check paths and registered provider availability without launching Python."""
    _prefix(identifier)
    if not preference.enabled:
        return False,"Desabilitado nas configurações."
    if not preference.directory:
        return False,"Pasta do modelo não configurada."
    directory = Path(preference.directory)
    if not directory.is_absolute() or not directory.is_dir():
        return False,"Pasta do modelo não encontrada."
    if preference.python_executable:
        executable = Path(preference.python_executable)
        if not executable.is_absolute() or not executable.is_file():
            return False,"Executável Python não encontrado."
    if registry is None:
        if identifier == 'kandinsky-imagesr':
            from .restoration_ai_kandinsky_provider import KandinskyProvider
            registry = ModelRegistry({identifier: KandinskyProvider(preference)})
        elif identifier == 'lama':
            from .restoration_ai_lama_provider import LamaProvider
            registry = ModelRegistry({identifier: LamaProvider(preference)})
        else:
            registry = ModelRegistry()
    return registry.status(identifier,preference.directory)
