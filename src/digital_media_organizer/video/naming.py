"""Pipeline contracts; implementation tracked in docs/backlog.md."""

from __future__ import annotations

from pathlib import PurePosixPath
from typing import Literal
from .models import Movie, Variant, NamingPolicy

def render_movie_path(movie: Movie, variant: Variant, *, extension: str, policy: NamingPolicy) -> PurePosixPath:
    """Build a deterministic relative folder and filename for a resolved movie.
    Use the catalog title and release year, then the policy's optional verified
    ID and any edition tag. Append version and split suffixes to the video
    stem and preserve the supplied extension. Sanitize individual components
    for the target filesystem. Reject invalid fields or unsafe components.
    Collision detection across files belongs to propose_changes.
    """
    raise NotImplementedError("render_movie_path is not implemented")

def render_subtitle_path(video_target: PurePosixPath, *, extension: str, language: str | None, flag: Literal["forced", "sdh"] | None) -> PurePosixPath:
    """Return a sibling path derived from the associated video's complete stem.
    Preserve its edition, version and split part. Append the known language,
    then the supplied forced or sdh flag, followed by the subtitle extension.
    Omit unknown language. Reject path separators in suffix fields. Calling
    code must first resolve which video owns the subtitle.
    """
    raise NotImplementedError("render_subtitle_path is not implemented")
