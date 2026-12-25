import importlib.util
import sys
from pathlib import Path

import pytest

SCRIPT = (
    Path(__file__).resolve().parents[1]
    / ".agents/skills/conventional-commits/scripts/check_commit_message.py"
)
SPEC = importlib.util.spec_from_file_location("check_commit_message", SCRIPT)
assert SPEC is not None and SPEC.loader is not None
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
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


def test_checks_commit_type_against_changed_paths() -> None:
    assert MODULE.validate_message("feat(cli): add command", ["scripts/new_notebook.py"]) is None
    assert MODULE.validate_message("docs: update guide", ["README.md"]) is None
    error = MODULE.validate_message("docs: update guide", ["src/data_science_template/core.py"])
    assert error is not None and "does not fit" in error


def test_checks_known_scope_against_changed_paths() -> None:
    assert MODULE.validate_message("fix(notebooks): repair EDA", ["notebooks/01_eda.py"]) is None
    error = MODULE.validate_message("fix(notebooks): repair EDA", ["src/core.py"])
    assert error is not None and "Scope 'notebooks'" in error


def test_allows_unknown_scope_for_team_defined_areas() -> None:
    assert MODULE.validate_message("feat(analysis): add result", ["src/core.py"]) is None
