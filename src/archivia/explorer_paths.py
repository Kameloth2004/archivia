"""Shared read-only explorer path validation."""
from __future__ import annotations

import os
import stat
from pathlib import Path

def _junction(path: Path) -> bool:
    check = getattr(os.path, "isjunction", None)
    if check is not None:
        return bool(check(path))
    if os.name != "nt":
        return False
    # Windows Python 3.10/3.11: lstat retains the mount-point reparse tag.
    try:
        info = path.lstat()
    except (FileNotFoundError, NotADirectoryError):
        return False
    return getattr(info, "st_reparse_tag", None) == stat.IO_REPARSE_TAG_MOUNT_POINT


def contains_link(path: Path) -> bool:
    """Reject symlinks and junctions in all components, before resolving."""
    return any(part.is_symlink() or _junction(part)
               for part in reversed((path, *path.parents)))


def safe_directory(root: Path, candidate: Path) -> Path | None:
    """Somente pastas reais dentro da origem, sem symlinks/junctions."""
    try:
        if contains_link(root) or not root.is_dir():
            return None
        if candidate.is_symlink() or _junction(candidate) or not candidate.is_dir():
            return None
        # Verificar componentes ANTES de resolve(): resolve() ocultaria
        # symlinks/junctions existentes nos diretórios intermediários.
        base = root.expanduser().absolute()
        proposed = candidate.expanduser().absolute()
        segments = proposed.relative_to(base).parts
        if ".." in segments:
            return None
        current = base
        for segment in segments:
            current = current / segment
            if current.is_symlink() or _junction(current):
                return None
        canonical_root = base.resolve(strict=True)
        canonical_target = current.resolve(strict=True)
        canonical_target.relative_to(canonical_root)
        return canonical_target
    except (ValueError, OSError, RuntimeError):
        return None


