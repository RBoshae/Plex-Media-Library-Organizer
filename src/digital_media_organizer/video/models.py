"""Pipeline contracts; implementation tracked in docs/backlog.md."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import PurePosixPath
from typing import Literal, Mapping
from ..core.models import Snapshot, Finding, PlanRow

Role = Literal["movie", "subtitle", "artwork", "metadata", "extra", "episode", "unknown"]

Convention = Literal["plex", "release", "legacy", "unstructured"]

@dataclass(frozen=True)
class Evidence:
    field: Literal["title", "year", "imdb", "tmdb", "edition", "version", "part", "language", "subtitle_flag"]
    value: str
    origin: Literal["filename", "folder", "probe", "reviewer"]
    raw: str

@dataclass(frozen=True)
class ParsedName:
    file_id: str
    role: Role
    convention: Convention
    clues: tuple[Evidence, ...]  # Can include competing values
    unparsed: tuple[str, ...]
    issues: tuple[str, ...]

@dataclass(frozen=True)
class Movie:
    title: str
    year: int
    imdb_id: str | None
    tmdb_id: int | None

@dataclass(frozen=True)
class Match:
    selected: Movie | None
    candidates: tuple[Movie, ...]
    issues: tuple[str, ...]

@dataclass(frozen=True)
class Variant:
    edition: str | None
    version: str | None
    part: int | None

@dataclass(frozen=True)
class NamingPolicy:
    include_id: Literal["none", "imdb", "tmdb"]
    target_filesystem: Literal["windows", "posix"]

@dataclass(frozen=True)
class Plan:
    plan_id: str
    snapshot: Snapshot
    parsed: Mapping[str, ParsedName]
    matches: Mapping[str, Match]
    findings: tuple[Finding, ...]
    rows: tuple[PlanRow, ...]
