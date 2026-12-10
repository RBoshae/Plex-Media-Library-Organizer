"""Pipeline contracts; implementation tracked in docs/backlog.md."""

from __future__ import annotations

from typing import Literal, Protocol, Sequence
from .models import Movie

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
