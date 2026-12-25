# Notebooks

The twelve source Marimo `.py` files live in `.template/` and follow the topics in [Coen Meintjes's notebook collection](https://github.com/CoenMeintjes/data_science_notebook_templates):

| File | Topic |
| --- | --- |
| `01_exploratory_data_analysis.py` | Discover, structure, clean, join, validate, present |
| `02_hypothesis_test.py` | Hypotheses, sampling, tests, p-value interpretation |
| `03_simple_linear_regression.py` | One-predictor OLS and diagnostics |
| `04_multiple_linear_regression.py` | Multivariable OLS and diagnostics |
| `05_binomial_logistic_regression.py` | Binary classification and metrics |
| `06_naive_bayes.py` | Naive Bayes classification |
| `07_k_means.py` | Scaled clustering and cluster selection |
| `08_decision_tree.py` | Tree classification and tuning |
| `09_random_forest.py` | Forest classification and tuning |
| `10_gradient_boosting.py` | XGBoost classification and tuning (optional extra) |
| `11_project_notebook.py` | Plan, analyze, construct, execute |
| `12_model_evaluation.py` | Train, validate, test, and compare models |

These are original, synthetic-data teaching examples. The Rich CLI copies a source into `notebooks/` and adds your study metadata. Replace demonstration data, questions, constraints, and assumptions before real research. Keep reusable transformations in `src/data_science_template/` and record each run in `docs/research-log.md`.

Run from the project root: `uv run python scripts/new_notebook.py`, then `uv run marimo edit notebooks/01_your-slug.py` (substitute the generated filename).
For template 10, first run `uv sync --extra boosting` and then use `uv run --extra boosting marimo edit notebooks/10_your-slug.py`.
