from digital_media_organizer.cli import main
from digital_media_organizer.core.files import execute_filepath_changes
from digital_media_organizer.video.organizer import MovieOrganizer


def test_preview_does_not_move_files(tmp_path, monkeypatch):
    source = tmp_path / "old.mkv"
    target = tmp_path / "new.mkv"
    source.write_bytes(b"movie")
    monkeypatch.setenv("OMDB_API_KEY", "test-key")
    monkeypatch.setattr(MovieOrganizer, "plan_changes",
                        lambda *args, **kwargs: {str(source): str(target)})
    assert main(["video", "organize", str(tmp_path)]) == 0
    assert source.exists()
    assert not target.exists()
    assert main(["video", "organize", str(tmp_path), "--apply"]) == 0
    assert not source.exists()
    assert target.read_bytes() == b"movie"


def test_existing_destination_is_preserved(tmp_path):
    source = tmp_path / "old.mkv"
    target = tmp_path / "new.mkv"
    source.write_bytes(b"original")
    target.write_bytes(b"existing")
    execute_filepath_changes({str(source): str(target)})
    assert source.read_bytes() == b"original"
    assert target.read_bytes() == b"existing"
