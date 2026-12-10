"""Shared file operations."""
import os
from pathlib import Path
from typing import Mapping


def execute_filepath_changes(changes: Mapping[str, str]) -> None:
    """Move files without overwriting an existing destination.

    Uses hard links followed by unlinking the original to avoid an overwrite
    race. Cross-filesystem moves are intentionally rejected.
    """
    for old, new in changes.items():
        source, destination = Path(old), Path(new)
        if source == destination:
            continue
        try:
            destination.parent.mkdir(parents=True, exist_ok=True)
            os.link(source, destination, follow_symlinks=False)
            source.unlink()
        except OSError as exc:
            print(f"Unable to move {source} to {destination}: {exc}")
