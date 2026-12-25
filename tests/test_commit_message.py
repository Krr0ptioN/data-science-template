import importlib.util
from pathlib import Path

import pytest

SCRIPT = (
    Path(__file__).resolve().parents[1]
    / ".agents/skills/conventional-commits/scripts/check_commit_message.py"
)
SPEC = importlib.util.spec_from_file_location("check_commit_message", SCRIPT)
assert SPEC is not None and SPEC.loader is not None
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


@pytest.mark.parametrize(
    "message",
    [
        "feat(cli): add notebook prompt",
        "fix!: correct schema\n\nBREAKING CHANGE: update column names",
        "docs: explain provenance\n\nRecord source checksums.",
    ],
)
def test_accepts_conventional_commits(message: str) -> None:
    assert MODULE.validate_message(message) is None


@pytest.mark.parametrize(
    "message",
    [
        "Add notebook prompt",
        "feature: add notebook prompt",
        "feat(cli): ",
        "feat: add notebook prompt\nBody without blank line",
        "feat: " + "x" * 70,
    ],
)
def test_rejects_invalid_commits(message: str) -> None:
    assert MODULE.validate_message(message) is not None
