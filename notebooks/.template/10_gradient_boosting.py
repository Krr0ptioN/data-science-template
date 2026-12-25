"""XGBoost classification and tuning template using synthetic demonstration data."""

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    from pathlib import Path

    import marimo as mo
    import plotly.express as px
    import polars as pl
    from sklearn.datasets import make_classification
    from sklearn.metrics import accuracy_score, balanced_accuracy_score, confusion_matrix
    from sklearn.model_selection import GridSearchCV, StratifiedKFold, train_test_split
    from xgboost import XGBClassifier

    return (
        GridSearchCV,
        Path,
        StratifiedKFold,
        XGBClassifier,
        accuracy_score,
        balanced_accuracy_score,
        confusion_matrix,
        make_classification,
        mo,
        pl,
        px,
        train_test_split,
    )


@app.cell
def _(mo):
    mo.md(
        """
        # Gradient boosting with XGBoost

        **Study question, outcome, population, researcher, date, run ID:** TODO  
        **Dataset source, license, version, SHA-256:** TODO in `docs/data-dictionary.md`  
        **Protocol, exclusions, seed, and commit:** TODO in `docs/research-log.md`

        This synthetic example demonstrates a train-only search and one held-out test.
        Replace it with a documented dataset before interpreting any result.
        """
    )
    return


@app.cell
def _(make_classification, train_test_split):
    features, target = make_classification(
        n_samples=240,
        n_features=8,
        n_informative=4,
        n_redundant=1,
        random_state=42,
    )
    feature_names = [f"feature_{index}" for index in range(features.shape[1])]
    x_train, x_test, y_train, y_test = train_test_split(
        features, target, test_size=0.25, stratify=target, random_state=42
    )
    return feature_names, x_test, x_train, y_test, y_train


@app.cell
def _(GridSearchCV, StratifiedKFold, XGBClassifier, x_train, y_train):
    search = GridSearchCV(
        XGBClassifier(n_estimators=50, eval_metric="logloss", random_state=42, n_jobs=1),
        {"max_depth": [2, 4], "learning_rate": [0.05, 0.2]},
        cv=StratifiedKFold(n_splits=3, shuffle=True, random_state=42),
        scoring="balanced_accuracy",
        n_jobs=1,
    )
    search.fit(x_train, y_train)
    model = search.best_estimator_
    return model, search


@app.cell
def _(mo, search):
    mo.md(
        f"## Training-only cross-validation\n\nBest parameters: `{search.best_params_}`; "
        f"mean balanced accuracy: **{search.best_score_:.3f}**. "
        "The test set was not used to select the model."
    )
    return


@app.cell
def _(
    accuracy_score,
    balanced_accuracy_score,
    confusion_matrix,
    mo,
    model,
    x_test,
    y_test,
):
    predictions = model.predict(x_test)
    accuracy = accuracy_score(y_test, predictions)
    balanced_accuracy = balanced_accuracy_score(y_test, predictions)
    matrix = confusion_matrix(y_test, predictions)
    mo.md(
        f"""
        ## Held-out evaluation

        Accuracy: **{accuracy:.3f}**; balanced accuracy: **{balanced_accuracy:.3f}**.
        Confusion matrix (rows = true class, columns = predicted class):
        `{matrix.tolist()}`.

        For real data, report prevalence, class-specific errors, uncertainty,
        validation design, and a baseline comparator.
        """
    )
    return


@app.cell
def _(feature_names, model, pl, px):
    importances = pl.DataFrame(
        {"feature": feature_names, "importance": model.feature_importances_}
    ).sort("importance", descending=True)
    px.bar(
        importances.to_pandas(),
        x="feature",
        y="importance",
        title="XGBoost feature importance (synthetic data)",
    )
    return


@app.cell
def _(Path, mo, model):
    output = Path(__file__).resolve().parents[2] / "artifacts" / "xgboost_demo.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    model.save_model(output)
    mo.md(
        f"Saved the **synthetic demonstration** model to `{output}`. "
        "Record the model version, training data hash, feature order, and validation "
        "results before retaining a real model."
    )
    return


@app.cell
def _(mo):
    mo.md(
        """
        ## Interpretation and next steps

        Inspect calibration, class imbalance, subgroup behavior, leakage, and stability.
        Feature importance does not establish causality. Record failed searches,
        unexpected results, protocol changes, and the exact output path in the log.
        """
    )
    return


if __name__ == "__main__":
    app.run()
