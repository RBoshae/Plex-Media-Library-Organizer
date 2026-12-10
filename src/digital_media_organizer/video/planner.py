"""Pipeline contracts; implementation tracked in docs/backlog.md."""

from __future__ import annotations

from typing import Mapping, Sequence
from ..core.models import Snapshot, Finding
from .models import ParsedName, Match, NamingPolicy, Plan

def propose_changes(snapshot: Snapshot, parsed: Mapping[str, ParsedName], matches: Mapping[str, Match], *, policy: NamingPolicy, findings: Sequence[Finding] = ()) -> Plan:
    """Build one proposed row per inventoried file without moving anything.
    Join evidence by file ID, resolve variants and group associated assets.
    Render candidate targets and check the whole plan for collisions after
    filesystem normalization. Preserve editions and alternate resolutions.
    Use Keep for an existing canonical path. Flag ambiguous identities,
    ownership or targets for review. Health findings may suggest recovery;
    all actions still require review before execution.
    """
    raise NotImplementedError("propose_changes is not implemented")
