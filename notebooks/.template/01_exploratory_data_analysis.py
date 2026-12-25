"""A reproducible EDA record. Edit the research prompts before using real data."""

import marimo

__generated_with = "0.17.0"
app = marimo.App(width="medium")


@app.cell
def _():
    from pathlib import Path

    import duckdb
    import marimo as mo
    import plotly.express as px
    import polars as pl

    return Path, duckdb, mo, pl, px


@app.cell
def _(mo):
    mo.md(
        """
        # Exploratory data analysis

        **Researcher / date / run ID:** TODO  
        **Research question and planned outcome:** TODO  
        **Protocol or preregistration:** TODO  
        **Dataset source, version, license, retrieval date, SHA-256:** see `docs/data-dictionary.md`  
        **Commit and environment:** record the commit and `uv.lock` revision in `docs/research-log.md`.

        This notebook uses synthetic sample data. Any patterns below are demonstrations, not findings.
        """
    )
    return


@app.cell
def _(Path, pl):
    project_root = next(
        parent
        for parent in Path(__file__).resolve().parents
        if (parent / "pyproject.toml").exists()
    )
    data_path = project_root / "data" / "sample" / "observations.csv"
    raw = pl.read_csv(data_path)
    return data_path, raw


@app.cell
def _(data_path, mo, raw):
    mo.md(
        f"""
        ## 1. Discover

        Source: `{data_path}`. Rows: **{raw.height}**; columns: **{raw.width}**.

        Record the population, collection method, license, row unit, time span, and expected
        keys in `docs/data-dictionary.md`. Note selection bias and any unavailable fields.
        """
    )
    return


@app.cell
def _(raw):
    raw.head(10)
    return


@app.cell
def _(mo, raw):
    schema_summary = [(name, str(dtype)) for name, dtype in raw.schema.items()]
    mo.md(
        "## 2. Structure\n\nConfirm types, units, row granularity, keys, and whether categorical "
        "values need normalization. Document every change."
    )
    schema_summary
    return


@app.cell
def _(pl, raw):
    cleaned = raw.with_columns(
        pl.col("group").str.strip_chars().str.to_lowercase(),
        pl.col("site").str.strip_chars().str.to_lowercase(),
    )
    return (cleaned,)


@app.cell
def _(cleaned, mo):
    missing = cleaned.null_count().transpose(include_header=True)
    duplicate_ids = cleaned.select("participant_id").is_duplicated().sum()
    mo.md(
        "## 3. Clean\n\nInspect missingness, duplicate keys, outliers, and impossible values. "
        "Specify whether to retain, exclude, or impute each case before proceeding."
    )
    missing
    return duplicate_ids, missing


@app.cell
def _(mo):
    mo.md(
        "## 4. Join\n\nThe sample has one table, so there is no join. For real sources, "
        "record join keys, expected cardinality, unmatched rows, and duplicate expansion. "
        "Assert row counts before and after each join."
    )
    return


@app.cell
def _(cleaned, duckdb, duplicate_ids, mo, pl):
    assert duplicate_ids == 0, "participant_id must be unique"
    assert cleaned.select(pl.col("group").is_in(["control", "treatment"]).all()).item()
    assert cleaned.select(pl.col("age").is_between(0, 120).all()).item()
    assert cleaned.select(pl.col("baseline").is_not_null().all()).item()
    assert cleaned.select(pl.col("followup").is_not_null().all()).item()
    group_counts = duckdb.sql(
        'SELECT "group", count(*) AS n FROM cleaned GROUP BY 1 ORDER BY 1'
    ).pl()
    mo.md(
        "## 5. Validate\n\nThese assertions are sample-specific. Replace them with constraints "
        "justified by the actual study and document failures, exclusions, and corrections."
    )
    group_counts
    return (group_counts,)


@app.cell
def _(cleaned, pl, px):
    plot_data = cleaned.with_columns((pl.col("followup") - pl.col("baseline")).alias("change"))
    figure = px.box(
        plot_data.to_pandas(),
        x="group",
        y="change",
        points="all",
        title="Sample change by group (synthetic data)",
        labels={"change": "Followup minus baseline (arbitrary units)"},
    )
    figure
    return (plot_data,)


@app.cell
def _(cleaned, mo, pl, px):
    numeric_summary = cleaned.select("age", "baseline", "followup").describe()
    baseline_followup_correlation = cleaned.select(pl.corr("baseline", "followup")).item()
    relationship_plot = px.scatter(
        cleaned.to_pandas(),
        x="baseline",
        y="followup",
        color="group",
        title="Sample baseline and followup relationship (synthetic data)",
    )
    mo.vstack(
        [
            mo.md(
                "Review distributions, potential outliers, group balance, and relationships. "
                f"Sample baseline–followup correlation: {baseline_followup_correlation:.2f}. "
                "Record any pattern as exploratory."
            ),
            numeric_summary,
            relationship_plot,
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(
        """
        ## 6. Present

        - **Descriptive observations:** TODO; report counts, missingness, distribution, and uncertainty.
        - **Unexpected or negative results:** TODO; include validation failures and failed attempts.
        - **Interpretation and limitations:** TODO; do not infer causality from an EDA plot.
        - **Decisions and next analysis:** TODO; distinguish exploratory follow-ups from preregistered tests.
        - **Reproduction:** record the input hash, commit, `uv.lock`, command, and output paths.

        Copy the dated entry into `docs/research-log.md` before sharing results.
        """
    )
    return


if __name__ == "__main__":
    app.run()
