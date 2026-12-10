"""Pipeline contracts; implementation tracked in docs/backlog.md."""

from __future__ import annotations

from typing import Literal
from ..core.models import Snapshot, Finding

def check_health(snapshot: Snapshot, *, depth: Literal["quick", "full"]) -> tuple[Finding, ...]:
    """Read media and return findings keyed to the snapshot's file IDs.
    Quick mode probes streams, samples bytes and decodes short windows.
    Full mode also decodes complete streams and compares available reference
    checksums. Record coverage and offsets. Distinguish decode failures from
    unavailable tools or inaccessible files. Zero samples alone warrant
    review. This operation reports evidence and leaves media in place.
    """
    raise NotImplementedError("check_health is not implemented")
