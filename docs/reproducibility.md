# Reproducibility checklist

1. State the research question, intended population, outcomes, and analysis plan before examining results.
2. Record dataset provenance and access constraints in `docs/data-dictionary.md`; retain an immutable raw copy.
3. Commit code, `pyproject.toml`, and `uv.lock`; record a commit hash in each research-log entry.
4. Record filtering, joins, missing-data treatment, validation failures, and any protocol changes.
5. Use fixed random seeds where randomness matters; log software versions and hardware when results depend on them.
6. Keep train, validation, and test data separate. Fit preprocessing only on training data; report leakage checks and uncertainty.
7. Save generated figures and tables under `artifacts/` and record the command that created them.
8. Document limitations, negative findings, and deviations alongside positive results.
9. Replace the template title, contributors, license, and `CITATION.cff` metadata before publishing a derived project.
