"""Shared read-only explorer path validation."""
from __future__ import annotations

import os
from pathlib import Path

def _junction(path: Path) -> bool:
    return bool(getattr(os.path, "isjunction", lambda _p: False)(path))


def safe_directory(root: Path, candidate: Path) -> Path | None:
    """Somente pastas reais dentro da origem, sem symlinks/junctions."""
    try:
        if root.is_symlink() or _junction(root) or not root.is_dir():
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


