"""Miniaturas de áudio: capa incorporada ou símbolo musical local.

Gera QImage em thread, sem áudio nem reprodução e sem escrever arquivos.
"""
from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QFont, QImage, QPainter, QPen

from .audio_artwork import read_audio_artwork


AUDIO_THUMB_SIDE = 128


def audio_placeholder(side: int = AUDIO_THUMB_SIDE) -> QImage:
    """Retorna miniatura musical vetorial rasterizada para QImage, sem arquivos extras."""
    side = max(32, min(int(side), 256))
    image = QImage(side, side, QImage.Format.Format_ARGB32)
    image.fill(QColor("#1b3049"))
    painter = QPainter(image)
    try:
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        painter.setPen(QPen(QColor("#3d6789"), max(1, side // 100)))
        painter.setBrush(QColor("#253e5c"))
        margin = max(8, side // 10)
        painter.drawRoundedRect(
            margin, margin, side - 2 * margin, side - 2 * margin,
            side * 0.12, side * 0.12,
        )
        painter.setPen(QColor("#d9f0ff"))
        font = QFont("Segoe UI Symbol")
        font.setPixelSize(int(side * 0.58))
        font.setBold(True)
        painter.setFont(font)
        painter.drawText(
            image.rect(), Qt.AlignmentFlag.AlignCenter, "♫",
        )
    finally:
        painter.end()
    return image


def generate_audio_thumbnail(path: str, side: int = AUDIO_THUMB_SIDE) -> QImage:
    """Extrai capa opcional ou retorna ícone musical, sempre somente leitura."""
    image = read_audio_artwork(path, max_side=side)
    return image if not image.isNull() else audio_placeholder(side)
