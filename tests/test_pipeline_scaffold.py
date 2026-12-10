from pathlib import Path

import pytest

from digital_media_organizer.core.scanner import scan_directory
from digital_media_organizer.video import workflow
from digital_media_organizer.core.models import Preview


def test_scanner_is_explicitly_unimplemented(tmp_path):
    with pytest.raises(NotImplementedError, match="scan_directory"):
        scan_directory(tmp_path)


@pytest.mark.parametrize("blockers,apply", [(("collision",), True), ((), False)])
def test_workflow_never_executes_without_clean_approved_preview(monkeypatch, blockers, apply):
    monkeypatch.setattr(workflow, "import_decisions", lambda *a, **kw: ())
    monkeypatch.setattr(workflow, "preview_changes", lambda *a, **kw: Preview("plan", (), blockers, {}))
    def unexpected(*args, **kwargs):
        pytest.fail("executor should not run")
    monkeypatch.setattr(workflow, "apply_changes", unexpected)
    with pytest.raises(ValueError):
        workflow.execute_reviewed_plan(None, Path("review.xlsx"), {}, Path("journal"), apply=apply)
