"""Proposed Python 3.10+ interfaces for the movie organizer. Design stub."""
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from typing import Literal, Mapping, Protocol, Sequence

Role = Literal["movie", "subtitle", "artwork", "metadata", "extra", "episode", "unknown"]
Convention = Literal["plex", "release", "legacy", "unstructured"]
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
class Evidence:
    field: Literal["title", "year", "imdb", "tmdb", "edition", "version", "part", "language", "subtitle_flag"]
    value: str
    origin: Literal["filename", "folder", "probe", "reviewer"]
    raw: str  # Original text that supports this interpretation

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

class Catalog(Protocol):
    def by_id(self, provider: Literal["imdb", "tmdb"], value: str) -> Movie | None:
        """Look up one provider-qualified movie ID and return its catalog record.
        Return None for a valid lookup with no movie match. Surface provider or
        network failures separately so an outage cannot be mistaken for a miss.
        """
        ...
    def search(self, title: str, *, year: int | None) -> Sequence[Movie]:
        """Return plausible movie records for the title, narrowed by year when supplied.
        An empty sequence means the lookup completed without matches. Preserve
        competing releases for the resolver and propagate provider failures.
        """
        ...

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
class Plan:
    plan_id: str
    snapshot: Snapshot
    parsed: Mapping[str, ParsedName]
    matches: Mapping[str, Match]
    findings: tuple[Finding, ...]
    rows: tuple[PlanRow, ...]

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

def scan_directory(root: Path, *, recursive: bool = False) -> Snapshot:
    """Inventory files under root and assign IDs stable for the life of this scan.
    Read paths, sizes and modification times. With recursive=False, inspect
    only direct children. Keep paths relative to root and avoid following
    links outside it. Surface unreadable directories as scan errors.
    """
    ...
def parse_movie_name(file: FileRecord, *, siblings: Sequence[FileRecord]) -> ParsedName:
    """Extract naming clues without contacting a catalog or changing files.
    Separate the final extension, classify the role, then parse explicit Plex
    tags before release-name suffixes. Parse the folder independently. Use
    siblings to recognize collections, split sets and ambiguous companions.
    Keep each clue's raw spelling and origin. For Blade.Runner.2049.2017,
    retain 2049 in the title candidate and 2017 as a possible release year.
    Return conflicts and leftover tokens even when no title can be resolved.
    """
    ...
def resolve_movie(parsed: ParsedName, catalog: Catalog) -> Match:
    """Select a movie only when catalog evidence supports a single identity.
    Try explicit IDs first and cross-check title and year clues. Otherwise
    search plausible title/year combinations. Return selected=None with
    candidates and reasons for conflicting evidence or multiple matches.
    Record lookup failures distinctly so the owner can retry later.
    """
    ...
def resolve_variant(parsed: ParsedName) -> tuple[Variant, tuple[str, ...]]:
    """Interpret edition, version and split-part evidence independently.
    Keep a named cut as an edition and an encode label as a version. Treat
    a part marker as a split only when the parsed evidence supports it.
    Preserve installment words in titles such as Breaking Dawn Part 2.
    Return the supported fields and issues for any unresolved choices.
    """
    ...
def render_movie_path(movie: Movie, variant: Variant, *, extension: str, policy: NamingPolicy) -> PurePosixPath:
    """Build a deterministic relative folder and filename for a resolved movie.
    Use the catalog title and release year, then the policy's optional verified
    ID and any edition tag. Append version and split suffixes to the video
    stem and preserve the supplied extension. Sanitize individual components
    for the target filesystem. Reject invalid fields or unsafe components.
    Collision detection across files belongs to propose_changes.
    """
    ...
def render_subtitle_path(video_target: PurePosixPath, *, extension: str, language: str | None, flag: Literal["forced", "sdh"] | None) -> PurePosixPath:
    """Return a sibling path derived from the associated video's complete stem.
    Preserve its edition, version and split part. Append the known language,
    then the supplied forced or sdh flag, followed by the subtitle extension.
    Omit unknown language. Reject path separators in suffix fields. Calling
    code must first resolve which video owns the subtitle.
    """
    ...
def check_health(snapshot: Snapshot, *, depth: Literal["quick", "full"]) -> tuple[Finding, ...]:
    """Read media and return findings keyed to the snapshot's file IDs.
    Quick mode probes streams, samples bytes and decodes short windows.
    Full mode also decodes complete streams and compares available reference
    checksums. Record coverage and offsets. Distinguish decode failures from
    unavailable tools or inaccessible files. Zero samples alone warrant
    review. This operation reports evidence and leaves media in place.
    """
    ...
def propose_changes(snapshot: Snapshot, parsed: Mapping[str, ParsedName], matches: Mapping[str, Match], *, policy: NamingPolicy, findings: Sequence[Finding] = ()) -> Plan:
    """Build one proposed row per inventoried file without moving anything.
    Join evidence by file ID, resolve variants and group associated assets.
    Render candidate targets and check the whole plan for collisions after
    filesystem normalization. Preserve editions and alternate resolutions.
    Use Keep for an existing canonical path. Flag ambiguous identities,
    ownership or targets for review. Health findings may suggest recovery;
    all actions still require review before execution.
    """
    ...
def export_workbook(plan: Plan, destination: Path) -> None:
    """Write a macro-free review workbook at destination from the saved plan.
    Include plan/schema identifiers, immutable source fields, proposed
    targets and evidence. Initialize decisions to Pending and identify the
    editable decision, action, target and note fields. Write to a temporary
    file first so an interrupted export cannot leave a partial workbook.
    """
    ...
def import_decisions(workbook: Path, *, original: Plan) -> tuple[Review, ...]:
    """Read the saved workbook and reconcile rows against the original plan.
    Match immutable file IDs regardless of row order or filtering. Accept
    only supported actions, decisions and permitted target edits. Reject
    foreign plans, duplicate IDs, altered source evidence and executable
    formulas in operational fields. Treat omitted rows as pending.
    Return reviewer choices without accessing or changing the movie files.
    """
    ...
def preview_changes(original: Plan, reviews: Sequence[Review], *, roots: Mapping[str, Path]) -> Preview:
    """Return approved operations, resolved root mappings and preflight blockers.
    Validate plan identity, current source fingerprints, target containment,
    companion decisions, permissions and collisions across approved rows
    and existing files. A stale source or unsafe target identifies the row
    and reason in blockers. Preview performs no filesystem mutations.
    """
    ...
def apply_changes(preview: Preview, *, original: Plan, journal: Path) -> tuple[MoveResult, ...]:
    """Execute an explicitly requested, blocker-free preview for the original plan.
    Revalidate each operation against live paths and journal intent before
    moving. Never overwrite an existing target. Across filesystems, copy to
    a temporary file, verify its full hash and publish it before removing the
    source. Journal verification and return per-file results. On retry, use
    the journal and live evidence to skip completed moves and flag ambiguous
    partial operations for reconciliation.
    """
    ...
