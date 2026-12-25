# Data Science Research Template

A GitHub template for reproducible, notebook-led research with [uv](https://docs.astral.sh/uv/), [Marimo](https://docs.marimo.io/), Polars, DuckDB, Plotly, Patito, SymPy, statistical tools, and scikit-learn. The sample data is synthetic and exists only to demonstrate the workflow.

## Start a study

1. Select **Use this template** on GitHub, then rename the project and update `pyproject.toml`, `CITATION.cff`, and the license holder.
2. Install [uv](https://docs.astral.sh/uv/getting-started/installation/) and run `uv sync`.
   Enable commit-message validation with `python3 .agents/skills/conventional-commits/scripts/check_commit_message.py --install`.
3. Record the question and protocol in `docs/research-log.md`, and document datasets in `docs/data-dictionary.md`.
4. Run `uv run python scripts/new_notebook.py` and select one of the twelve templates in `notebooks/.template/`. See `notebooks/README.md` for the catalog. Install the optional XGBoost example with `uv sync --extra boosting`.
5. Edit the generated file with `uv run marimo edit notebooks/01_your-slug.py`. Run `uv run marimo run notebooks/01_your-slug.py` for a presentation, or export it to `artifacts/` for a static report.

The Rich CLI prompts for the title, researcher, question, dataset, hypothesis, outcome, and exploratory/confirmatory status. It writes a new notebook under `notebooks/` and refuses to overwrite an existing file. For example, `uv run python scripts/new_notebook.py --template 02 --slug pilot-test` starts from the hypothesis-test template. Replace the demonstration dataset and record its provenance before drawing conclusions.

The EDA notebook starts with the committed sample CSV. Change its dataset path to an authorized file under `data/raw/`, then update the data dictionary and research log. The notebook follows **Discover → Structure → Clean → Join → Validate → Present**; each stage asks for a recorded decision.

## Layout

```text
data/{sample,raw,interim,processed}/   sample fixture and local datasets
notebooks/.template/                  twelve source Marimo templates
notebooks/                            generated study notebooks
src/data_science_template/             reusable Python code
tests/                                 focused checks for reusable code
docs/                                  provenance, log, reproducibility, skills
artifacts/                             local figures, tables, reports
.agents/skills/                        project research skill
scripts/new_notebook.py                 prompted notebook generator
```

## Tools and checks

`uv.lock` pins the environment. Core packages cover columnar data (`polars`, `patito`), SQL (`duckdb`), visualization (`plotly`, `matplotlib`, `seaborn`), numerical and symbolic work (`numpy`, `scipy`, `sympy`), statistical modeling (`statsmodels`), machine learning (`scikit-learn`), and interoperability (`pandas`). `xgboost` is an optional extra for notebook 10. Add other domain-specific libraries only when the research question requires them.

```bash
uv run ruff check .
uv run ruff format --check .
uv run pytest
uv run marimo export html --no-sandbox notebooks/.template/01_exploratory_data_analysis.py -o artifacts/eda.html
```

See [research practices](docs/reproducibility.md), [data policy](data/README.md), and [agent skills](docs/skills.md). The twelve notebook topics and workflows follow [Coen Meintjes's collection](https://github.com/CoenMeintjes/data_science_notebook_templates). The research log follows [Columbia ReaDI's laboratory notebook guidance](https://research.columbia.edu/sites/research.columbia.edu/files/content/RCT%20content/ReaDI%20Program/tutorial_LabNotebook_V9.pdf). The requested [bimeobed project template](https://github.com/bimeobed/data-science-template) is a related reference. No upstream code or data is copied.
