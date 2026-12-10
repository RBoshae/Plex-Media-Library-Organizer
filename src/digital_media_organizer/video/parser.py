"""Pipeline contracts; implementation tracked in docs/backlog.md."""

from __future__ import annotations

from typing import Sequence
from ..core.models import FileRecord
from .models import ParsedName

def parse_movie_name(file: FileRecord, *, siblings: Sequence[FileRecord]) -> ParsedName:
    """Extract naming clues without contacting a catalog or changing files.
    Separate the final extension, classify the role, then parse explicit Plex
    tags before release-name suffixes. Parse the folder independently. Use
    siblings to recognize collections, split sets and ambiguous companions.
    Keep each clue's raw spelling and origin. For Blade.Runner.2049.2017,
    retain 2049 in the title candidate and 2017 as a possible release year.
    Return conflicts and leftover tokens even when no title can be resolved.
    """
    raise NotImplementedError("parse_movie_name is not implemented")
