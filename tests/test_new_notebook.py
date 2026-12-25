import ast
from pathlib import Path

import pytest

from data_science_template.new_notebook import StudyDetails, create_notebook, resolve_template


def test_creates_personalized_marimo_notebook(tmp_path: Path) -> None:
    template = tmp_path / ".template" / "02_hypothesis_test.py"
    template.parent.mkdir()
    template.write_text('import marimo\napp = marimo.App(width="medium")\n', encoding="utf-8")
    details = StudyDetails(
        title="Baseline study",
        researcher="Ada",
        question="Does treatment change the outcome?",
        data_source="data/raw/study.csv",
        hypothesis="Treatment changes the mean",
        outcome="Change score",
        status="exploratory",
    )

    created = create_notebook(template, "baseline-study", details, tmp_path)
    text = created.read_text(encoding="utf-8")
    assert created.name == "02_baseline-study.py"
    assert "Baseline study" in text
    assert "data/raw/study.csv" in text
    ast.parse(text)
    with pytest.raises(FileExistsError):
        create_notebook(template, "baseline-study", details, tmp_path)


def test_rejects_unknown_template_and_unsafe_slug(tmp_path: Path) -> None:
    template = tmp_path / "01_eda.py"
    template.write_text('app = marimo.App(width="medium")', encoding="utf-8")
    with pytest.raises(ValueError, match="Unknown template"):
        resolve_template("13", [template])

    details = StudyDetails("Title", "Ada", "Question", "", "", "", "exploratory")
    with pytest.raises(ValueError, match="Slug"):
        create_notebook(template, "../escape", details, tmp_path / "out")
