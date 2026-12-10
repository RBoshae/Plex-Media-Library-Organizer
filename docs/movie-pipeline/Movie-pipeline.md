# Movie organizer pipeline

```mermaid
flowchart TD
    scan["scan_directory"] --> parse["parse_movie_name"]
    parse --> identity["resolve_movie · confirm title and year"]
    parse --> variant["resolve_variant · identify edition, version and part"]
    identity --> plan["propose_changes"]
    variant --> plan
    scan -. optional .-> health["check_health · quick or full"]
    health --> plan
    plan --> workbook["export_workbook · pending decisions"]
    workbook --> reviewer["Reviewer approves, edits or skips rows"]
    reviewer --> review["import_decisions · compare with saved plan"]
    review --> preview["preview_changes · validate approved operations"]
    preview -->|Blockers| reviewer
    preview -->|Ready and user chooses to proceed| apply["apply_changes · recheck, execute and journal"]
```

During planning, `render_movie_path` builds the relative video target and
`render_subtitle_path` derives a companion target from that video's stem.
Unresolved names stay open for review. A health finding can suggest moving
a file to the configured recovery folder. That move goes through the same
approval and preview as a rename.

## How a year-shaped word survives parsing

```mermaid
flowchart TD
    input["Blade.Runner.2049.2017.1080p.mkv"] --> parse["Read 1080p as a version clue and preserve .mkv"]
    parse --> match["Check Blade Runner 2049 and release year 2017 against the catalog"]
    match -->|Confirmed title and version| folder["Blade Runner 2049 (2017)/"]
    folder --> video["Blade Runner 2049 (2017) - 1080p.mkv"]
    match -->|Conflicting evidence| review["Request review before assigning a target"]
```
