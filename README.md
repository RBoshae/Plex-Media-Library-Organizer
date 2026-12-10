# Digital Media Organizer (DMO)

A Python tool for organizing personal digital media libraries. Currently supports
movie organization using OMDb metadata and Plex-compatible naming. Music and
photo organization are planned, not implemented.

## Install

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[test]'
```

Set your OMDb API key in the environment (or use the legacy ignored keys.py file):

```bash
export OMDB_API_KEY="your-key"
```

Optional: create user-specified-strings.txt in the working directory with one
unwanted filename string per line.

## Usage

Preview proposed changes (default; no files moved):

```bash
dmo video organize /path/to/movies --recursive --silent
```

After reviewing the preview, explicitly apply:

```bash
dmo video organize /path/to/movies --recursive --silent --apply
```

Apply regenerates the plan. Review carefully; metadata can change between runs.
Current execution does not overwrite files and only supports same-filesystem moves
on filesystems supporting hard links. Audit logs, rollback and associated-file
moves are not implemented yet.

The original python run.py PATH launcher remains available. It now previews by
default, and requires --apply to move files.

## Architecture

- core: shared file operations and configuration
- video: movie metadata lookup, naming and move planning
- cli: media-specific commands
- Future modules: music (audio tags) and photos (EXIF and chronology)

The existing PlexMovieOrganizer import remains available for compatibility.

## Tests

```bash
python -m pytest -q
```

Movie tests mock OMDb metadata and do not require an API key or network access.

## Planned movie pipeline

The typed pipeline scaffold lives in `core/` and `video/`. The new workflow
is not wired to the CLI yet; unimplemented stages raise NotImplementedError.
See [design](docs/movie-pipeline/Movie-pipeline.md) and
[implementation tickets](docs/backlog.md). The existing CLI remains unchanged.
