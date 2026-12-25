"""Simple linear regression template with synthetic demonstration data."""

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    from pathlib import Path

    import marimo as mo
    import plotly.express as px
    import polars as pl
    from sklearn.linear_model import LinearRegression
    from sklearn.metrics import mean_absolute_error, r2_score
    from sklearn.model_selection import train_test_split

    return Path, LinearRegression, mean_absolute_error, mo, pl, px, r2_score, train_test_split


@app.cell
def _(mo):
    mo.md(
        """
        # Simple linear regression

        **Researcher / date / run ID:** TODO  
        **Question, outcome, predictor, unit, and planned estimand:** TODO  
        **Data source, license, SHA-256, split rule, commit, environment:** TODO

        The committed data are synthetic. These fitted numbers are only a workflow demonstration.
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
    assert table.select(pl.all().is_not_null().all()).row(0) == (True,) * table.width
    return sample_path, table


@app.cell
def _(mo, px, table):
    mo.md(
        "## Inspect\n\nCheck units, missingness, outliers, linearity, and whether rows are independent."
    )
    px.scatter(
        x=table["baseline"].to_list(),
        y=table["followup"].to_list(),
        color=table["group"].to_list(),
        labels={"x": "Baseline", "y": "Followup"},
    )
    return


@app.cell
def _(LinearRegression, mean_absolute_error, mo, px, r2_score, table, train_test_split):
    features = table.select("baseline").to_numpy()
    target = table["followup"].to_numpy()
    x_train, x_test, y_train, y_test = train_test_split(
        features, target, test_size=0.25, random_state=42
    )
    model = LinearRegression().fit(x_train, y_train)
    predictions = model.predict(x_test)
    mae = mean_absolute_error(y_test, predictions)
    r2 = r2_score(y_test, predictions)
    mo.md(
        f"## Fit and evaluate\n\nSlope: **{model.coef_[0]:.3f}**; intercept: "
        f"**{model.intercept_:.3f}**; held-out MAE: **{mae:.3f}**; "
        f"held-out R²: **{r2:.3f}**. The test set has only {len(y_test)} rows."
    )
    residual_figure = px.scatter(
        x=predictions,
        y=y_test - predictions,
        labels={"x": "Predicted followup", "y": "Held-out residual"},
        title="Residual diagnostic (synthetic sample)",
    )
    residual_figure.add_hline(y=0, line_dash="dash")
    residual_figure
    return


@app.cell
def _(mo):
    mo.md(
        """
        ## Diagnose and report

        Inspect residuals for nonlinearity, unequal variance, dependence, and influential points.
        State uncertainty, split strategy, sample size, leakage checks, limitations, and whether
        the goal is prediction or explanation. Log all exclusions and decisions in `docs/research-log.md`.
        """
    )
    return


if __name__ == "__main__":
    app.run()
