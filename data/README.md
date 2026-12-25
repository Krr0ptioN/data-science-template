# Data layout

- `sample/`: tiny synthetic, committed data for testing the workflow. No research claims should use it.
- `raw/`: immutable source files. Record source, license, retrieval date, checksum, and access limits in `docs/data-dictionary.md`.
- `interim/`: reversible cleaning and joins.
- `processed/`: analysis-ready data with documented generation commands.

The last three directories are ignored by Git. Keep sensitive or licensed datasets in approved storage, not this repository. Share a data access procedure and checksums so others can reproduce results when authorized.
