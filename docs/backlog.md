# Digital Media Organizer — movie pipeline backlog

Base design: [pipeline](movie-pipeline/Movie-pipeline.md), [interface contract](movie-pipeline/movie_pipeline.pyi), [naming contract](movie-pipeline/Movie-filename-contract.txt).

Status: all implementation tickets are open. IDs are proposed tracking identifiers, not published GitHub issues. Keep legacy CLI functional until the new pipeline passes end-to-end acceptance. Each ticket includes tests; do not operate on real media in tests.

| ID | Priority | Title | Depends on |
|---|---|---|---|
| DMO-001 | P0 | Inventory and snapshot | Scaffold |
| DMO-002 | P0 | Offline filename parser | 001 |
| DMO-003 | P0 | Variant resolution | 002 |
| DMO-004 | P0 | Canonical target rendering | 003 |
| DMO-005 | P0 | Catalog adapter and identity resolution | 002 |
| DMO-006 | P0 | Whole-inventory plan and companions | 004, 005 |
| DMO-007 | P0 | Persist plans and export review workbook | 006 |
| DMO-008 | P0 | Import review decisions | 007 |
| DMO-009 | P0 | Preflight approved operations | 008 |
| DMO-010 | P0 | Journaled safe executor | 009 |
| DMO-011 | P1 | Optional media health checks | 001 |
| DMO-012 | P0 | Integrate staged CLI and retire legacy execution | 010 |
| DMO-013 | P1 | Duplicate evidence and reverse planning | 010 |
| DMO-014 | P2 | Music discovery and design | 012 |
| DMO-015 | P2 | Photo discovery and design | 012 |

## DMO-001 — Inventory and snapshot
Implement core/scanner.py: scan_directory.
- [ ] Record source-relative paths, stable per-scan IDs, size and mtime in ns.
- [ ] Direct and recursive modes; deterministic ordering; no escaping through symlinks.
- [ ] Surface missing/unreadable roots and entries; never write media.
- [ ] Test nested directories, empty roots, symlinks and failures using temporary files.
- [ ] Replace the scaffold-only scanner assertion with behavioral tests.

## DMO-002 — Offline filename parser
Implement video/parser.py.
- [ ] Classify movie, subtitle, artwork, metadata, extra, episode and unknown.
- [ ] Preserve raw evidence, extension, unknown tokens, folder clues and conflicts.
- [ ] Recognize structured Plex and legacy tags before release syntax.
- [ ] Cover Blade Runner 2049, 1917, WALL-E, repeated extensions and conflicting years from filename contract.
- [ ] No catalog calls or file modifications.

## DMO-003 — Variant resolution
Implement video/resolver.py: resolve_variant.
- [ ] Distinguish edition, version and split part.
- [ ] Retain installment title words and report competing evidence.
- [ ] Test Director's Cut, 3D HSBS, Breaking Dawn Part 2 and CD1/CD2.

## DMO-004 — Canonical target rendering
Implement video/naming.py.
- [ ] Render movie folder and stem with verified optional IDs, editions, versions and parts.
- [ ] Render subtitle suffixes from associated video stem.
- [ ] Validate Windows/SMB and POSIX components, reserved names and traversal.
- [ ] Golden cases from naming contract; never rename a media extension.

## DMO-005 — Catalog adapter and identity resolution
Implement video/catalog.py and resolve_movie in resolver.py.
- [ ] Implement OMDb adapter for title/year and ID; preserve competing candidates.
- [ ] Verify identity clues; distinguish no match, conflicts and provider failure.
- [ ] Mock HTTP calls; cover timeout, malformed responses, remakes and explicit IDs.
- [ ] API keys never appear in logs.

## DMO-006 — Whole-inventory plan and companions
Implement video/planner.py.
- [ ] One row per file including unknowns; keep already-canonical paths.
- [ ] Resolve variant and associated assets; retain ambiguous rows without executable targets.
- [ ] Detect case-folded and normalized collisions, split sets and duplicate target risks.
- [ ] Test mixed directories, subtitle ownership, alternate encodes and recovery suggestions.

## DMO-007 — Persist plans and export review workbook
Implement video/review.py: export_workbook and versioned plan serialization.
- [ ] Persist original plan with stable IDs and schema version.
- [ ] Export macro-free workbook, pending decisions and explicit editable fields.
- [ ] Atomic export; preserve source evidence and prevent formula injection.
- [ ] Test round trip, interrupted export and non-ASCII names.

## DMO-008 — Import review decisions
Implement video/review.py: import_decisions.
- [ ] Match IDs independent of sorting; omitted rows remain pending.
- [ ] Reject altered immutable fields, duplicate IDs, foreign plans and formulas.
- [ ] Accept only allowed actions, decisions and safe relative target edits.

## DMO-009 — Preflight approved operations
Implement video/review.py: preview_changes.
- [ ] Validate source fingerprints, target containment, permissions and existing destinations.
- [ ] Validate companion decisions and collisions across approved rows.
- [ ] Return blockers without mutations; test stale sources, symlink escapes and path traversal.

## DMO-010 — Journaled safe executor
Implement video/executor.py: apply_changes and journal helpers.
- [ ] Require explicit apply and blocker-free preview; revalidate live paths.
- [ ] Never overwrite; journal intent before mutation and verify result after.
- [ ] Cross-filesystem copy to temporary file, hash verify and publish safely before source removal.
- [ ] Recover or report partial operations; retries are idempotent.
- [ ] Test injected failures, existing destinations and interruption using fixtures.

## DMO-011 — Optional media health checks
Implement video/health.py.
- [ ] Quick probe and sample decode; full decode and available checksum comparison.
- [ ] Distinguish failed, suspect and inconclusive; report unavailable tools.
- [ ] Findings never independently authorize moves; test mocked probes.

## DMO-012 — Integrate staged CLI and retire legacy execution
Wire CLI to workflow.py.
- [ ] Separate plan/export, review preview and explicit apply commands.
- [ ] Persist and reload plan across invocations; never regenerate an approved plan silently.
- [ ] Expose useful exit codes and summaries; keep legacy imports until migration documented.
- [ ] End-to-end fixture: ingest → plan → workbook → approval → preview → apply → journal.
- [ ] Do not enable new apply path before DMO-010 is complete.

## DMO-013 — Duplicate evidence and reverse planning
- [ ] Distinguish equal hashes, alternate encodes and unresolved duplicates.
- [ ] Build reviewed reverse plans from verified journal entries; never silently delete.
- [ ] Test interrupted moves, stale targets and reverse collisions.

## DMO-014 — Music discovery and design
- [ ] Define audio metadata, artist/album/track naming and compilation handling.
- [ ] Identify reusable scanner, review and executor contracts.
- [ ] Document fixture cases before implementation.

## DMO-015 — Photo discovery and design
- [ ] Define EXIF timestamp precedence, timezones, RAW/JPEG and sidecar relationships.
- [ ] Define chronological naming, duplicates and metadata preservation.
- [ ] Identify reusable workflow contracts; document fixtures before implementation.
