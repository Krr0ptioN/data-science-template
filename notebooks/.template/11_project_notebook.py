"""Project workflow template: Plan, Analyze, Construct, Execute."""

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    from pathlib import Path

    import duckdb
    import marimo as mo
    import polars as pl

    return Path, duckdb, mo, pl


@app.cell
def _(mo):
    mo.md(
        """
        # Project notebook

        ## 1. Plan

        **Researcher / date / run ID:** TODO  
        **Question and planned outcome:** TODO  
        **Protocol, population, inclusion criteria, and unit of observation:** TODO  
        **Dataset source, version, license, and SHA-256:** TODO  
        **Decision thresholds and analysis status:** TODO

        This example uses a tiny synthetic file to illustrate the workflow.
        No causal or scientific conclusion follows from its group comparison.
        """
    )
    return


@app.cell
def _(Path, pl):
    source_path = Path(__file__).resolve().parents[2] / "data/sample/observations.csv"
    sample = pl.read_csv(source_path)
    assert sample["participant_id"].n_unique() == sample.height
    return sample, source_path


@app.cell
def _(mo, sample, source_path):
    mo.md(
        f"""
        ## 2. Analyze

        Source: `{source_path}`; rows: **{sample.height}**; columns: **{sample.width}**.
        Check missingness, units, data collection, selection bias, exclusions, and
        whether the sample supports the intended question. Record issues and any
        changes in `docs/data-dictionary.md` and `docs/research-log.md`.
        """
    )
    sample.null_count()
    return


@app.cell
def _(mo):
    mo.md(
        """
        ## 3. Construct

        Two equivalent, reproducible implementations below calculate descriptive
        mean follow-up change by group: a Polars expression and a DuckDB query.
        Define the estimand, missing-data rule, and valid comparison before
        replacing the demonstration data.
        """
    )
    return


@app.cell
def _(pl, sample):
    polars_result = (
        sample.with_columns((pl.col("followup") - pl.col("baseline")).alias("change"))
        .group_by("group")
        .agg(pl.col("change").mean().alias("mean_change"))
        .sort("group")
    )
    return (polars_result,)


@app.cell
def _(duckdb, sample):
    connection = duckdb.connect()
    connection.register("sample_data", sample.to_pandas())
    duckdb_result = connection.sql(
        'SELECT "group", AVG(followup - baseline) AS mean_change '
        "FROM sample_data GROUP BY 1 ORDER BY 1"
    ).pl()
    connection.close()
    return (duckdb_result,)


@app.cell
def _(duckdb_result, mo, polars_result):
    assert polars_result["group"].to_list() == duckdb_result["group"].to_list()
    for first, second in zip(
        polars_result["mean_change"], duckdb_result["mean_change"], strict=True
    ):
        assert abs(first - second) < 1e-10
    mo.md(
        "## 4. Execute\n\nThe two implementations agree on the synthetic sample. "
        "Record actual output paths, input hash, commit, environment, failures, "
        "interpretation, limitations, and next step in `docs/research-log.md`."
    )
    polars_result
    return


if __name__ == "__main__":
    app.run()
