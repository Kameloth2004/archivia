"""Preferências do player multimídia, persistidas via QSettings da V2.

Nenhuma configuração contém caminhos de arquivos pessoais. Valores ausentes
ou inválidos preservam o padrão seguro de reprodução manual.
"""
from __future__ import annotations

from PySide6.QtCore import QSettings


AUTOPLAY_KEY = "media/autoplay"


def _settings() -> QSettings:
    return QSettings(
        QSettings.Format.IniFormat, QSettings.Scope.UserScope,
        "ArchivIA", "Standard",
    )


def autoplay_enabled(settings: QSettings | None = None) -> bool:
    """Retorna True apenas para preferência explicitamente habilitada."""
    stored = (settings or _settings()).value(AUTOPLAY_KEY, False)
    if isinstance(stored, bool):
        return stored
    if isinstance(stored, int):
        return stored == 1
    if isinstance(stored, str):
        return stored.strip().lower() in {"true", "1", "yes", "on"}
    return False


def set_autoplay_enabled(enabled: bool, settings: QSettings | None = None) -> None:
    """Persiste somente a preferência booleana, sem afetar bibliotecas ou mídia."""
    config = settings or _settings()
    config.setValue(AUTOPLAY_KEY, bool(enabled))
    config.sync()
