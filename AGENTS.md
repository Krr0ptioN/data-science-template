# Agent guidance for research projects

## Before analysis

- Read `README.md`, `docs/reproducibility.md`, and the relevant dataset entry in `docs/data-dictionary.md`.
- Create study notebooks with `uv run python scripts/new_notebook.py`; keep `notebooks/.template/` as reusable source templates.
- State the research question, outcome, unit of observation, and planned analysis. Label exploratory findings as exploratory.
- Preserve `data/raw/`; write transformations to `data/interim/` or `data/processed/` with reproducible code.

## During work

- Prefer Polars for tabular transformations, DuckDB for SQL over files/tables, Plotly for interactive plots, and Marimo for reactive notebooks. Use Patito when an explicit table schema is valuable.
- Move repeated or consequential logic from notebooks to `src/data_science_template/` and add focused tests.
- Record sources, dataset hashes, exclusions, seeds, model splits, results, failed attempts, and decisions in `docs/research-log.md`.
- Never invent citations, empirical results, or data provenance. Keep secrets and restricted data out of Git.

## Before reporting

- Run `uv run ruff check .`, `uv run ruff format --check .`, and `uv run pytest`.
- Explain assumptions, uncertainty, limitations, and whether a result is exploratory or confirmatory.
- For reusable methods, cite the original source and update `CITATION.cff` for a derived published project.

## Commits

Follow [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/) for every new commit:

```text
<type>[optional scope][!]: <short imperative description>

[optional body explaining why and validation]

[optional footer(s)]
```

- Use `feat` for new capabilities, `fix` for corrections, and `docs`, `test`, `refactor`, `perf`, `build`, `ci`, or `chore` where appropriate.
- Use a scope such as `notebooks`, `data`, `cli`, or `docs` when it clarifies the affected area. Keep the subject concise and describe one coherent change per commit.
- Mark incompatible changes with `!` after the type/scope or a `BREAKING CHANGE: <explanation>` footer. Explain migration steps in the body.
- Include relevant validation in the body for code changes. Do not claim tests ran unless they did.
- Enable the `conventional-commits` skill's `commit-msg` check once after cloning with `python3 .agents/skills/conventional-commits/scripts/check_commit_message.py --install`. The hook validates type, optional scope and breaking marker, subject length, and body separation. Keep the prose rules above for intent that cannot be checked mechanically.
