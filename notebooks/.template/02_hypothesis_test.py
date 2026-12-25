"""Hypothesis testing template with synthetic demonstration data."""

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    from pathlib import Path

    import marimo as mo
    import polars as pl
    from scipy import stats

    return Path, mo, pl, stats


@app.cell
def _(mo):
    mo.md(
        """
        # Hypothesis test

        **Researcher / date / run ID:** TODO  
        **Question, population, outcome, and comparison:** TODO  
        **Preregistered null, alternative, alpha, and primary endpoint:** TODO  
        **Input provenance, version, access, SHA-256, commit, environment:** TODO

        This demonstration uses synthetic sample data. It cannot support a scientific claim.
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
    sample_path = project_root / "data/sample/observations.csv"
    observations = pl.read_csv(sample_path).with_columns(
        (pl.col("followup") - pl.col("baseline")).alias("change")
    )
    assert observations["participant_id"].n_unique() == observations.height
    return observations, sample_path


@app.cell
def _(mo, observations, pl, sample_path):
    counts = observations.group_by("group").agg(
        pl.len().alias("n"),
        pl.col("change").mean().alias("mean_change"),
        pl.col("change").std().alias("sd_change"),
    )
    mo.md(
        f"## Inspect and plan\n\nSource: `{sample_path}`. Inspect distributions, missingness, "
        "sampling, independence, and variance before choosing a test."
    )
    counts
    return (counts,)


@app.cell
def _(mo, observations, stats):
    control = observations.filter(observations["group"] == "control")["change"].to_numpy()
    treatment = observations.filter(observations["group"] == "treatment")["change"].to_numpy()
    result = stats.ttest_ind(treatment, control, equal_var=False)
    one_sample = stats.ttest_1samp(treatment, popmean=0)
    mean_difference = float(treatment.mean() - control.mean())
    mo.md(
        f"## Demonstration result\n\nWelch t statistic: **{result.statistic:.3f}**; "
        f"two-sided p-value: **{result.pvalue:.3g}**; observed mean difference: "
        f"**{mean_difference:.3f}** arbitrary units. An additional one-sample test of "
        f"treatment change against zero gives p = **{one_sample.pvalue:.3g}**. "
        "This second analysis is illustrative and would need prespecification and multiplicity "
        "handling in a real study. A p-value is not an effect size or the probability the null is true."
    )
    return


@app.cell
def _(mo):
    mo.md(
        """
        ## Report and limitations

        - Record the estimand, effect estimate, confidence interval, sample sizes, and missing data treatment.
        - Check distribution and study design assumptions; use a paired or nonparametric test when appropriate.
        - Report all planned tests and multiplicity handling, including null and negative results.
        - Explain departures from the preregistered analysis and limits to causal interpretation.
        - Add the command, input hash, commit, and conclusion to `docs/research-log.md`.
        """
    )
    return


if __name__ == "__main__":
    app.run()
