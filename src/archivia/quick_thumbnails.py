"""Bounded, read-only QML media previews using existing V2 decoders."""
from __future__ import annotations

from collections import OrderedDict
from threading import Lock
import stat

from PySide6.QtGui import QImage
from PySide6.QtQuick import QQuickImageProvider

from .audio_thumbnails import generate_audio_thumbnail
from .explorer_paths import _junction, safe_directory
from .file_identity import file_identity
from .image_decode import decode_preview
from .inventory import CATEGORY_BY_EXTENSION

IMAGE_EXTENSIONS = frozenset((".jpg", ".jpeg", ".jfif", ".png", ".webp", ".bmp", ".gif", ".tif", ".tiff", ".avif"))
MAX_BYTES = 40 * 1024 * 1024
MAX_PIXELS = 32_000_000
MAX_SIDE = 320
MAX_VIDEO_CACHE = 128


def valid_item(item):
    """Check the original directory scope and the physical file identity."""
    if item is None:
        return False
    root, path, identity = item
    try:
        if (safe_directory(root, path.parent) is None
                or path.is_symlink() or _junction(path)):
            return False
        info = path.stat(follow_symlinks=False)
        return stat.S_ISREG(info.st_mode) and file_identity(info) == identity
    except (OSError, ValueError, RuntimeError):
        return False


class QuickThumbnails(QQuickImageProvider):
    def __init__(self):
        super().__init__(QQuickImageProvider.ImageType.Image)
        self._lock = Lock()
        self._items = {}
        self._video = OrderedDict()

    def replace(self, items):
        with self._lock:
            self._items = dict(items)
            self._video.clear()

    def item(self, identifier):
        with self._lock:
            return self._items.get(identifier)

    def has_video(self, identifier):
        with self._lock:
            if identifier not in self._video:
                return False
            self._video.move_to_end(identifier)
            return True

    def publish_video(self, identifier, item, image):
        if image.isNull() or not valid_item(item):
            return False
        with self._lock:
            if self._items.get(identifier) != item:
                return False
            self._video[identifier] = image
            self._video.move_to_end(identifier)
            while len(self._video) > MAX_VIDEO_CACHE:
                self._video.popitem(last=False)
        return True

    def requestImage(self, identifier, size, requestedSize):
        item = self.item(identifier)
        if not valid_item(item):
            return QImage()
        _, path, identity = item
        try:
            category = CATEGORY_BY_EXTENSION.get(path.suffix.lower(), "outro")
            side = min(MAX_SIDE, max(1, requestedSize.width(), requestedSize.height())) if requestedSize.isValid() else MAX_SIDE
            if category == "video":
                with self._lock:
                    image = self._video.get(identifier, QImage())
            elif category == "audio" and identity[2] <= MAX_BYTES:
                image = generate_audio_thumbnail(str(path), min(side, 256))
            elif path.suffix.lower() in IMAGE_EXTENSIONS and identity[2] <= MAX_BYTES:
                image, _ = decode_preview(path, max_side=side, max_source_pixels=MAX_PIXELS)
            else:
                return QImage()
            if not valid_item(item) or self.item(identifier) != item:
                return QImage()
            size.setWidth(image.width())
            size.setHeight(image.height())
            return image
        except (OSError, ValueError, RuntimeError):
            return QImage()
