"""Pipeline contracts; implementation tracked in docs/backlog.md."""

from __future__ import annotations

from .catalog import Catalog
from .models import ParsedName, Match, Variant

def resolve_movie(parsed: ParsedName, catalog: Catalog) -> Match:
    """Select a movie only when catalog evidence supports a single identity.
    Try explicit IDs first and cross-check title and year clues. Otherwise
    search plausible title/year combinations. Return selected=None with
    candidates and reasons for conflicting evidence or multiple matches.
    Record lookup failures distinctly so the owner can retry later.
    """
    raise NotImplementedError("resolve_movie is not implemented")

def resolve_variant(parsed: ParsedName) -> tuple[Variant, tuple[str, ...]]:
    """Interpret edition, version and split-part evidence independently.
    Keep a named cut as an edition and an encode label as a version. Treat
    a part marker as a split only when the parsed evidence supports it.
    Preserve installment words in titles such as Breaking Dawn Part 2.
    Return the supported fields and issues for any unresolved choices.
    """
    raise NotImplementedError("resolve_variant is not implemented")
