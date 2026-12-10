"""Orchestrate planning separately from reviewed execution."""
from pathlib import Path
from typing import Literal, Mapping

from ..core.models import MoveResult
from ..core.scanner import scan_directory
from .catalog import Catalog
from .executor import apply_changes
from .health import check_health
from .models import NamingPolicy, Plan
from .parser import parse_movie_name
from .planner import propose_changes
from .resolver import resolve_movie
from .review import export_workbook, import_decisions, preview_changes


def plan_movie_organization(
    root: Path,
    catalog: Catalog,
    policy: NamingPolicy,
    *,
    recursive: bool = False,
    health_depth: Literal["quick", "full"] | None = None,
) -> Plan:
    """Wire the planned stage contracts; stages are currently stubs."""
    snapshot = scan_directory(root, recursive=recursive)
    parsed = {
        file.file_id: parse_movie_name(
            file,
            siblings=tuple(
                sibling for sibling in snapshot.files
                if sibling.file_id != file.file_id
                and sibling.source.parent == file.source.parent
            ),
        )
        for file in snapshot.files
    }
    matches = {
        file_id: resolve_movie(name, catalog)
        for file_id, name in parsed.items()
        if name.role == "movie"
    }
    findings = check_health(snapshot, depth=health_depth) if health_depth else ()
    return propose_changes(snapshot, parsed, matches, policy=policy, findings=findings)


def create_review_workbook(plan: Plan, destination: Path) -> None:
    export_workbook(plan, destination)


def execute_reviewed_plan(
    original: Plan,
    workbook: Path,
    roots: Mapping[str, Path],
    journal: Path,
    *,
    apply: bool = False,
) -> tuple[MoveResult, ...]:
    """Never invoke execution without explicit approval and clean preflight."""
    reviews = import_decisions(workbook, original=original)
    preview = preview_changes(original, reviews, roots=roots)
    if preview.blockers:
        raise ValueError("Preflight blockers: " + "; ".join(preview.blockers))
    if not apply:
        raise ValueError("Explicit apply=True is required")
    return apply_changes(preview, original=original, journal=journal)
