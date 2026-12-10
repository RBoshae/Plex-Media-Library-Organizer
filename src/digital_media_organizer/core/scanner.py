"""Pipeline contracts; implementation tracked in docs/backlog.md."""

from __future__ import annotations

from pathlib import Path
from .models import Snapshot

def scan_directory(root: Path, *, recursive: bool = False) -> Snapshot:
    """Inventory files under root and assign IDs stable for the life of this scan.
    Read paths, sizes and modification times. With recursive=False, inspect
    only direct children. Keep paths relative to root and avoid following
    links outside it. Surface unreadable directories as scan errors.
    """
    raise NotImplementedError("scan_directory is not implemented")
