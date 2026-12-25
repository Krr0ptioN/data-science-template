"""Multiple linear regression template with synthetic demonstration data."""

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    from pathlib import Path

    import marimo as mo
    import polars as pl
    from sklearn.linear_model import LinearRegression
    from sklearn.metrics import mean_absolute_error
    from sklearn.model_selection import train_test_split

    return (
        LinearRegression,
        Path,
        mean_absolute_error,
        mo,
        pl,
        train_test_split,
    )


@app.cell
def _(mo):
    mo.md(
        """
        # Multiple linear regression

        **Researcher / date / run ID:** TODO  
        **Outcome, predictors, confounders, and prespecified model:** TODO  
        **Input source, SHA-256, units, split strategy, commit, environment:** TODO

        Synthetic data below illustrate a pipeline, not a scientific model.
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
    table = pl.read_csv(sample_path)
    assert table["participant_id"].n_unique() == table.height
    return (table,)


@app.cell
def _(mo, table):
    mo.md(
        "## Inspect\n\nReview missingness, collinearity, nonlinear relationships, group "
        "balance, and the timing of each predictor relative to the outcome. Inspect "
        "predictor correlations or variance inflation factors before interpreting coefficients."
    )
    inspection = table.select("baseline", "age", "group", "followup").head()
    inspection
    return (inspection,)


@app.cell
def _(
    LinearRegression,
    inspection,
    mean_absolute_error,
    mo,
    pl,
    table,
    train_test_split,
):
    assert inspection.height > 0
    encoded = table.with_columns(
        (pl.col("group") == "treatment").cast(pl.Int8).alias("is_treatment")
    )
    features = encoded.select("baseline", "age", "is_treatment").to_numpy()
    target = encoded["followup"].to_numpy()
    x_train, x_test, y_train, y_test = train_test_split(
        features, target, test_size=0.25, random_state=42
    )
    model = LinearRegression().fit(x_train, y_train)
    predictions = model.predict(x_test)
    mae = mean_absolute_error(y_test, predictions)
    mo.md(
        f"## Fit and evaluate\n\nHeld-out MAE: **{mae:.3f}** on "
        f"{len(y_test)} synthetic rows. The binary group mapping is fixed in advance."
    )
    return


@app.cell
def _(mo):
    mo.md(
        """
        ## Diagnose and report

        Inspect residuals, leverage, collinearity, missingness, and subgroup performance.
        Report coefficients with uncertainty only when the model and study design justify
        interpretation. Document leakage checks, alternatives, negative findings, and all
        decisions in `docs/research-log.md`.
        """
    )
    return


if __name__ == "__main__":
    app.run()
