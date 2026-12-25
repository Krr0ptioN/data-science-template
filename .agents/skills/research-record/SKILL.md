---
name: research-record
description: Maintain provenance, reproducibility, and limitations for a data science research run.
---

# Research record

Use when starting or reporting a research analysis in this repository.

1. Read `docs/reproducibility.md` and the dataset's `docs/data-dictionary.md` entry.
2. State the question, planned outcome, row unit, source, license, and analysis status (exploratory or confirmatory).
3. Record a dated entry in `docs/research-log.md` with input hash, code commit, environment, procedure, parameters, seed, output paths, unexpected observations, and decisions.
4. Keep raw data immutable. Document transformations, missingness, exclusions, join cardinality, and failed checks.
5. Report observations separately from interpretation; include uncertainty, limitations, and deviations.
6. Validate code with Ruff and pytest, then export the Marimo notebook to confirm its cells execute before sharing results.
