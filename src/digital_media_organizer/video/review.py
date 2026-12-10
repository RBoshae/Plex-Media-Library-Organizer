"""Pipeline contracts; implementation tracked in docs/backlog.md."""

from __future__ import annotations

from pathlib import Path
from typing import Mapping, Sequence
from ..core.models import Review, Preview
from .models import Plan

def export_workbook(plan: Plan, destination: Path) -> None:
    """Write a macro-free review workbook at destination from the saved plan.
    Include plan/schema identifiers, immutable source fields, proposed
    targets and evidence. Initialize decisions to Pending and identify the
    editable decision, action, target and note fields. Write to a temporary
    file first so an interrupted export cannot leave a partial workbook.
    """
    raise NotImplementedError("export_workbook is not implemented")

def import_decisions(workbook: Path, *, original: Plan) -> tuple[Review, ...]:
    """Read the saved workbook and reconcile rows against the original plan.
    Match immutable file IDs regardless of row order or filtering. Accept
    only supported actions, decisions and permitted target edits. Reject
    foreign plans, duplicate IDs, altered source evidence and executable
    formulas in operational fields. Treat omitted rows as pending.
    Return reviewer choices without accessing or changing the movie files.
    """
    raise NotImplementedError("import_decisions is not implemented")

def preview_changes(original: Plan, reviews: Sequence[Review], *, roots: Mapping[str, Path]) -> Preview:
    """Return approved operations, resolved root mappings and preflight blockers.
    Validate plan identity, current source fingerprints, target containment,
    companion decisions, permissions and collisions across approved rows
    and existing files. A stale source or unsafe target identifies the row
    and reason in blockers. Preview performs no filesystem mutations.
    """
    raise NotImplementedError("preview_changes is not implemented")
