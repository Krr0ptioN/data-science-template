"""Decision-tree classification template using synthetic demonstration data."""

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import plotly.express as px
    import polars as pl
    from sklearn.datasets import make_classification
    from sklearn.metrics import accuracy_score, balanced_accuracy_score, confusion_matrix
    from sklearn.model_selection import GridSearchCV, StratifiedKFold, train_test_split
    from sklearn.tree import DecisionTreeClassifier

    return (
        DecisionTreeClassifier,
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
        # Decision tree classifier

        **Study question, outcome, population, researcher, date, run ID:** TODO  
        **Dataset source, license, version, SHA-256:** TODO in `docs/data-dictionary.md`  
        **Protocol, exclusions, seed, and commit:** TODO in `docs/research-log.md`

        This is a synthetic demonstration. Replace its data generator with an authorized
        dataset and define the target and unit of observation before fitting a model.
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
def _(DecisionTreeClassifier, GridSearchCV, StratifiedKFold, x_train, y_train):
    search = GridSearchCV(
        DecisionTreeClassifier(random_state=42),
        {"max_depth": [2, 4, 6], "min_samples_leaf": [2, 5]},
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
        title="Decision tree feature importance (synthetic data)",
    )
    return


@app.cell
def _(mo):
    mo.md(
        """
        ## Interpretation and next steps

        Record the split rule, missing-data handling, baseline comparator, class
        distribution, uncertainty, and sensitivity to `max_depth` and leaf size.
        Tree importance is descriptive and does not establish a causal effect.
        Document unexpected outcomes and protocol deviations in the research log.
        """
    )
    return


if __name__ == "__main__":
    app.run()
