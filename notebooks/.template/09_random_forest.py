"""Random-forest classification template using synthetic demonstration data."""

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import plotly.express as px
    import polars as pl
    from sklearn.datasets import make_classification
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.metrics import accuracy_score, balanced_accuracy_score, confusion_matrix
    from sklearn.model_selection import GridSearchCV, StratifiedKFold, train_test_split

    return (
        RandomForestClassifier,
        GridSearchCV,
        StratifiedKFold,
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
        # Random forest classifier

        **Study question, outcome, population, researcher, date, run ID:** TODO  
        **Dataset source, license, version, SHA-256:** TODO in `docs/data-dictionary.md`  
        **Protocol, exclusions, seed, and commit:** TODO in `docs/research-log.md`

        This synthetic demonstration is not research evidence. Replace its generator
        with documented data and define the target and unit of observation first.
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
def _(GridSearchCV, RandomForestClassifier, StratifiedKFold, x_train, y_train):
    search = GridSearchCV(
        RandomForestClassifier(n_estimators=60, random_state=42, n_jobs=1),
        {"max_depth": [3, 6], "min_samples_leaf": [2, 5]},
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
        "The test set was not used to choose these parameters."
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

        For a real study, report class definitions, prevalence, uncertainty, and the
        consequences of each error type. Keep test data out of model selection.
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
        title="Random forest feature importance (synthetic data)",
    )
    return


@app.cell
def _(mo):
    mo.md(
        """
        ## Interpretation and next steps

        Record split rules, missing-data handling, baseline comparator, class
        distribution, uncertainty, and sensitivity to tree count and depth.
        Impurity importance can favor some features and does not establish causality.
        Document unexpected outcomes and protocol deviations in the research log.
        """
    )
    return


if __name__ == "__main__":
    app.run()
