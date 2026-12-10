"""Pipeline contracts; implementation tracked in docs/backlog.md."""

from __future__ import annotations

from pathlib import Path
from ..core.models import Preview, MoveResult
from .models import Plan

def apply_changes(preview: Preview, *, original: Plan, journal: Path) -> tuple[MoveResult, ...]:
    """Execute an explicitly requested, blocker-free preview for the original plan.
    Revalidate each operation against live paths and journal intent before
    moving. Never overwrite an existing target. Across filesystems, copy to
    a temporary file, verify its full hash and publish it before removing the
    source. Journal verification and return per-file results. On retry, use
    the journal and live evidence to skip completed moves and flag ambiguous
    partial operations for reconciliation.
    """
    raise NotImplementedError("apply_changes is not implemented")
