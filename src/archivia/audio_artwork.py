"""Capas de arquivos de áudio locais, extraídas sem modificar a origem.

Mutagen é opcional. Metadados incompatíveis, arquivos sem capa e imagens
malformadas retornam None para que a interface mostre o ícone musical.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any

from PySide6.QtCore import QBuffer, QByteArray, QIODevice, QSize, Qt
from PySide6.QtGui import QImage, QImageReader


MAX_ARTWORK_BYTES = 8 * 1024 * 1024
MAX_ARTWORK_PIXELS = 24_000_000
ARTWORK_SIDE = 128


def _embedded_pictures(media: Any) -> list[tuple[int, bytes]]:
    """Seleciona capas frontais primeiro; aceita ID3, FLAC, MP4 e tags Vorbis."""
    candidates: list[tuple[int, bytes]] = []
    pictures = getattr(media, "pictures", None) or []
    for picture in pictures:
        raw = getattr(picture, "data", None)
        if isinstance(raw, bytes):
            candidates.append((0 if getattr(picture, "type", None) == 3 else 1, raw))

    tags = getattr(media, "tags", None)
    if tags is None:
        return sorted(candidates, key=lambda entry: entry[0])
    # ID3 APIC / PIC (MP3, WAV e AIFF conforme arquivo).
    for picture in getattr(tags, "values", lambda: [])():
        if getattr(picture, "FrameID", "") in ("APIC", "PIC"):
            raw = getattr(picture, "data", None)
            if isinstance(raw, bytes):
                candidates.append((0 if getattr(picture, "type", None) == 3 else 1, raw))
    # M4A/MP4 covr: dados de imagem em MP4Cover (subclasse de bytes).
    if hasattr(tags, "get"):
        for cover in tags.get("covr", []):
            if isinstance(cover, bytes):
                candidates.append((0, bytes(cover)))
    # OGG/Opus: METADATA_BLOCK_PICTURE em comentários base64.
    if hasattr(tags, "get"):
        for field in ("metadata_block_picture", "METADATA_BLOCK_PICTURE"):
            for encoded in tags.get(field, []):
                try:
                    import base64
                    from mutagen.flac import Picture
                    raw = base64.b64decode(encoded, validate=True)
                    if len(raw) <= MAX_ARTWORK_BYTES + 1024:
                        picture = Picture(raw)
                        candidates.append((
                            0 if picture.type == 3 else 1, picture.data,
                        ))
                except (ValueError, TypeError, ImportError):
                    continue
    return sorted(candidates, key=lambda entry: entry[0])


def decode_embedded_artwork(raw: bytes, *, max_side: int = ARTWORK_SIDE) -> QImage:
    """Decodifica capa pequena por Qt com limite de bytes/pixels."""
    if not raw or len(raw) > MAX_ARTWORK_BYTES or max_side <= 0:
        return QImage()
    device = QBuffer()
    device.setData(QByteArray(raw))
    if not device.open(QIODevice.OpenModeFlag.ReadOnly):
        return QImage()
    reader = QImageReader(device)
    reader.setAutoTransform(True)
    reader.setDecideFormatFromContent(True)
    dimensions = reader.size()
    if (not dimensions.isValid() or dimensions.width() <= 0
            or dimensions.height() <= 0
            or dimensions.width() * dimensions.height() > MAX_ARTWORK_PIXELS):
        return QImage()
    reader.setScaledSize(dimensions.scaled(
        QSize(max_side, max_side), Qt.AspectRatioMode.KeepAspectRatio,
    ))
    image = reader.read()
    return image if not image.isNull() else QImage()


def read_audio_artwork(path: str | Path, *, max_side: int = ARTWORK_SIDE) -> QImage:
    """Lê tags em modo somente leitura; imagem vazia quando não existe capa."""
    try:
        from mutagen import File as open_audio, MutagenError
    except ImportError:
        return QImage()
    try:
        media = open_audio(str(path))
        if media is None:
            return QImage()
        for _priority, raw in _embedded_pictures(media):
            image = decode_embedded_artwork(raw, max_side=max_side)
            if not image.isNull():
                return image
    except (OSError, ValueError, TypeError, RuntimeError, MutagenError):
        pass
    return QImage()
