"""Bounded, read-only QML thumbnails using the existing image decoder."""
from __future__ import annotations

from pathlib import Path
from threading import Lock

from PySide6.QtCore import QSize
from PySide6.QtGui import QImage
from PySide6.QtQuick import QQuickImageProvider

from .explorer_paths import _junction, safe_directory
from .file_identity import file_identity
from .image_decode import decode_preview

IMAGE_EXTENSIONS = frozenset((".jpg", ".jpeg", ".jfif", ".png", ".webp", ".bmp", ".gif", ".tif", ".tiff", ".avif"))
MAX_BYTES = 40 * 1024 * 1024
MAX_PIXELS = 32_000_000
MAX_SIDE = 320


class QuickThumbnails(QQuickImageProvider):
    def __init__(self):
        super().__init__(QQuickImageProvider.ImageType.Image)
        self._lock = Lock()
        self._items = {}

    def replace(self, items):
        with self._lock:
            self._items = dict(items)

    def requestImage(self, identifier, size, requestedSize):
        with self._lock:
            item = self._items.get(identifier)
        if item is None:
            return QImage()
        root, path, identity = item
        try:
            if (safe_directory(root, path.parent) is None
                    or path.is_symlink() or _junction(path) or not path.is_file()):
                return QImage()
            before = path.stat(follow_symlinks=False)
            if file_identity(before) != identity or before.st_size > MAX_BYTES:
                return QImage()
            side = min(MAX_SIDE, max(1, requestedSize.width(), requestedSize.height())) if requestedSize.isValid() else MAX_SIDE
            image, _ = decode_preview(path, max_side=side, max_source_pixels=MAX_PIXELS)
            if (path.is_symlink() or _junction(path)
                    or file_identity(path.stat(follow_symlinks=False)) != identity):
                return QImage()
            with self._lock:
                if self._items.get(identifier) != item:
                    return QImage()
            size.setWidth(image.width())
            size.setHeight(image.height())
            return image
        except (OSError, ValueError, RuntimeError):
            return QImage()
