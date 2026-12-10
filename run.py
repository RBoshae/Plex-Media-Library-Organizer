"""Legacy launcher for the video organizer."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))
from digital_media_organizer.cli import main

if __name__ == "__main__":
    raise SystemExit(main(["video", "organize", *sys.argv[1:]]))
