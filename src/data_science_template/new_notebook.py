"""Create a study-specific Marimo notebook from one of the numbered templates."""

from __future__ import annotations

import argparse
import re
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from rich.console import Console
from rich.prompt import Prompt
from rich.table import Table

PROJECT_ROOT = Path(__file__).resolve().parents[2]
NOTEBOOK_DIR = PROJECT_ROOT / "notebooks"
TEMPLATE_DIR = NOTEBOOK_DIR / ".template"
OUTPUT_DIR = NOTEBOOK_DIR
APP_LINE = 'app = marimo.App(width="medium")'
CONSOLE = Console()


@dataclass(frozen=True)
class StudyDetails:
    title: str
    researcher: str
    question: str
    data_source: str
    hypothesis: str
    outcome: str
    status: str


def available_templates(template_dir: Path = TEMPLATE_DIR) -> list[Path]:
    return sorted(template_dir.glob("[0-9][0-9]_*.py"))


def resolve_template(choice: str, templates: list[Path]) -> Path:
    matches = [
        path for path in templates if choice in {path.stem, path.name, path.stem.split("_", 1)[0]}
    ]
    if len(matches) != 1:
        raise ValueError(f"Unknown template: {choice}")
    return matches[0]


def create_notebook(template: Path, slug: str, details: StudyDetails, output_dir: Path) -> Path:
    if not re.fullmatch(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*", slug):
        raise ValueError("Slug must use lowercase letters, numbers, and single hyphens")
    if details.status not in {"exploratory", "confirmatory"}:
        raise ValueError("Status must be exploratory or confirmatory")
    if not all((details.title.strip(), details.researcher.strip(), details.question.strip())):
        raise ValueError("Title, researcher, and question are required")

    source = template.read_text(encoding="utf-8")
    if source.count(APP_LINE) != 1:
        raise ValueError(f"Expected one standard Marimo app declaration in {template}")

    record = (
        f"# {details.title}\n\n"
        f"**Researcher:** {details.researcher}  \n"
        f"**Created:** {date.today().isoformat()}  \n"
        f"**Status:** {details.status}  \n"
        f"**Question:** {details.question}  \n"
        f"**Hypothesis:** {details.hypothesis or 'To be specified'}  \n"
        f"**Outcome:** {details.outcome or 'To be specified'}  \n"
        f"**Data source:** {details.data_source or 'To be specified'}\n\n"
        "Record dataset version, checksum, license, protocol, and run details in "
        "`docs/data-dictionary.md` and `docs/research-log.md`. "
        "Replace the template's demonstration data before real analysis."
    )
    cell = (
        "\n\n@app.cell\n"
        "def _():\n"
        "    import marimo as study_mo\n\n"
        f"    study_mo.md({record!r})\n"
        "    return\n"
    )
    result = source.replace(APP_LINE, APP_LINE + cell, 1)
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / f"{template.stem[0:2]}_{slug}.py"
    with destination.open("x", encoding="utf-8") as handle:
        handle.write(result)
    return destination


def prompt(label: str, default: str = "") -> str:
    options = {"default": default} if default else {}
    return Prompt.ask(label, console=CONSOLE, **options).strip()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--template", help="Template number (01-12) or full stem")
    parser.add_argument("--slug", help="Output name, e.g. baseline-eda")
    parser.add_argument("--output-dir", type=Path, default=OUTPUT_DIR)
    args = parser.parse_args()

    templates = available_templates()
    if not templates:
        parser.error("No numbered notebooks found")
    table = Table(title="Marimo notebook templates")
    table.add_column("Number")
    table.add_column("Workflow")
    for path in templates:
        table.add_row(path.stem[:2], path.stem[3:].replace("_", " "))
    CONSOLE.print(table)

    try:
        template = resolve_template(args.template or prompt("Template number", "01"), templates)
        slug = args.slug or prompt("Notebook slug")
        details = StudyDetails(
            title=prompt("Study title"),
            researcher=prompt("Researcher"),
            question=prompt("Research question"),
            data_source=prompt("Dataset path or identifier", "To be specified"),
            hypothesis=prompt("Hypothesis", "To be specified"),
            outcome=prompt("Primary outcome", "To be specified"),
            status=prompt("Status: exploratory or confirmatory", "exploratory").lower(),
        )
        destination = create_notebook(template, slug, details, args.output_dir)
    except (ValueError, FileExistsError) as exc:
        parser.error(str(exc))

    CONSOLE.print(f"[green]Created[/green] {destination}")
    CONSOLE.print(f"Open with: uv run marimo edit {destination}")


if __name__ == "__main__":
    main()
