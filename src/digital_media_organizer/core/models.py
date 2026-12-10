"""Pipeline contracts; implementation tracked in docs/backlog.md."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from typing import Literal, Mapping

Decision = Literal["pending", "approve", "skip"]

Action = Literal["keep", "organize", "recover"]

@dataclass(frozen=True)
class FileRecord:
    file_id: str
    source: PurePosixPath  # Relative to the scan root, including extension
    size: int
    modified_ns: int

@dataclass(frozen=True)
class Snapshot:
    scan_id: str
    source_root: Path
    files: tuple[FileRecord, ...]

@dataclass(frozen=True)
class Finding:
    file_id: str
    check: str
    outcome: Literal["passed", "suspect", "failed", "inconclusive"]
    detail: str

@dataclass(frozen=True)
class PlanRow:
    file_id: str
    group_id: str | None
    action: Action
    target_root: str | None
    target: PurePosixPath | None
    issues: tuple[str, ...]

@dataclass(frozen=True)
class Review:
    plan_id: str
    row: PlanRow
    decision: Decision

@dataclass(frozen=True)
class Preview:
    plan_id: str
    approved: tuple[PlanRow, ...]
    blockers: tuple[str, ...]
    roots: Mapping[str, Path]

@dataclass(frozen=True)
class MoveResult:
    file_id: str
    state: Literal["verified", "skipped", "failed", "needs_reconciliation"]
    detail: str
