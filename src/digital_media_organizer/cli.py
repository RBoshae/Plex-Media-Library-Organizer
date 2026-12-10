"""Command line entry point."""
import argparse
from pathlib import Path

from .video.organizer import MovieOrganizer


def main(argv=None):
    parser = argparse.ArgumentParser(description="Digital Media Organizer")
    modules = parser.add_subparsers(dest="module", required=True)
    video = modules.add_parser("video", help="Organize movies")
    commands = video.add_subparsers(dest="command", required=True)
    organize = commands.add_parser("organize")
    organize.add_argument("path", type=Path)
    organize.add_argument("--recursive", action="store_true")
    organize.add_argument("--silent", action="store_true")
    mode = organize.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true", help="Preview only (default)")
    mode.add_argument("--apply", action="store_true", help="Execute planned changes")
    args = parser.parse_args(argv)
    if not args.path.is_dir():
        parser.error("path must be an existing directory")
    organizer = MovieOrganizer()
    if not organizer.api_key:
        parser.error("Set OMDB_API_KEY before organizing movies")
    changes = organizer.plan_changes(str(args.path.resolve()), recursive=args.recursive, silent=args.silent)
    organizer.print_planned_changes(changes)
    if args.apply:
        organizer.execute_filepath_changes(changes)
    else:
        print("Dry run: no files changed.")
    return 0
