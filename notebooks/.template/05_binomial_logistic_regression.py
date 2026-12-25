"""Binary logistic regression template with generated demonstration data."""

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import plotly.express as px
    from sklearn.datasets import make_classification
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import confusion_matrix, roc_auc_score
    from sklearn.model_selection import train_test_split
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler

    return (
        LogisticRegression,
        StandardScaler,
        confusion_matrix,
        make_classification,
        make_pipeline,
        mo,
        px,
        roc_auc_score,
        train_test_split,
    )


@app.cell
def _(mo):
    mo.md(
        """
        # Binomial logistic regression

        **Researcher / date / run ID:** TODO  
        **Question, positive class, population, predictors, intended use:** TODO  
        **Source/version/hash, split strategy, commit, environment:** TODO

        Generated data are synthetic and have no domain interpretation.
        """
    )
    return


@app.cell
def _(make_classification):
    features, labels = make_classification(
        n_samples=240,
        n_features=4,
        n_informative=3,
        n_redundant=0,
        weights=[0.65, 0.35],
        random_state=42,
    )
    return features, labels


@app.cell
def _(features, labels, mo, train_test_split):
    x_development, x_test, y_development, y_test = train_test_split(
        features, labels, test_size=0.2, stratify=labels, random_state=42
    )
    x_train, x_validation, y_train, y_validation = train_test_split(
        x_development,
        y_development,
        test_size=0.25,
        stratify=y_development,
        random_state=42,
    )
    mo.md(
        f"## Split and inspect\n\nTraining: **{len(y_train)}**; validation: "
        f"**{len(y_validation)}**; test: **{len(y_test)}** rows. "
        "For real studies, split by subject or time when needed "
        "and check prevalence, missingness, leakage, and class definitions."
    )
    return x_test, x_train, x_validation, y_test, y_train, y_validation


@app.cell
def _(
    LogisticRegression,
    StandardScaler,
    confusion_matrix,
    make_pipeline,
    mo,
    px,
    roc_auc_score,
    x_test,
    x_train,
    x_validation,
    y_test,
    y_train,
    y_validation,
):
    model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
    model.fit(x_train, y_train)
    probabilities = model.predict_proba(x_test)[:, 1]
    validation_probabilities = model.predict_proba(x_validation)[:, 1]
    predictions = (probabilities >= 0.5).astype(int)
    matrix = confusion_matrix(y_test, predictions)
    auc = roc_auc_score(y_test, probabilities)
    validation_auc = roc_auc_score(y_validation, validation_probabilities)
    mo.md(
        f"## Evaluate\n\nValidation ROC AUC: **{validation_auc:.3f}**; final "
        f"held-out test ROC AUC: **{auc:.3f}**. Confusion matrix at the "
        "illustrative 0.5 threshold (rows: actual 0/1; columns: predicted 0/1): "
        f"`{matrix.tolist()}`. Select tuning and thresholds with training/validation data "
        "before inspecting the test set."
    )
    px.histogram(x=probabilities, color=y_test.astype(str), nbins=20)
    return


@app.cell
def _(mo):
    mo.md(
        """
        ## Diagnose and report

        Assess calibration, uncertainty, class balance, subgroup errors, and whether
        nonlinear effects or interactions matter. Report threshold selection, all metrics,
        leakage checks, limitations, and negative results in `docs/research-log.md`.
        """
    )
    return


if __name__ == "__main__":
    app.run()
