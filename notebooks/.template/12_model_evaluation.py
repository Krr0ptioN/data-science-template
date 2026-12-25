"""Train, validation, and test evaluation template with synthetic data."""

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import plotly.express as px
    import polars as pl
    from sklearn.datasets import make_classification
    from sklearn.dummy import DummyClassifier
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import accuracy_score, balanced_accuracy_score, confusion_matrix
    from sklearn.model_selection import train_test_split

    return (
        DummyClassifier,
        LogisticRegression,
        RandomForestClassifier,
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
        # Model evaluation

        **Researcher / date / run ID, target, population, prediction horizon:** TODO  
        **Dataset source, version, license, SHA-256, eligibility criteria:** TODO  
        **Protocol, metric choice, seed, commit, environment:** TODO

        This synthetic demonstration compares a baseline and two candidate models.
        For real data, choose group-aware or time-aware splits when observations
        are related; define leakage checks and a decision rule before fitting.
        """
    )
    return


@app.cell
def _(make_classification, train_test_split):
    features, target = make_classification(
        n_samples=300,
        n_features=8,
        n_informative=4,
        n_redundant=1,
        random_state=42,
    )
    x_development, x_test, y_development, y_test = train_test_split(
        features, target, test_size=0.2, stratify=target, random_state=42
    )
    x_train, x_validation, y_train, y_validation = train_test_split(
        x_development,
        y_development,
        test_size=0.25,
        stratify=y_development,
        random_state=42,
    )
    return x_test, x_train, x_validation, y_test, y_train, y_validation


@app.cell
def _(accuracy_score, balanced_accuracy_score):
    def score_split(model, features, target):
        predictions = model.predict(features)
        return {
            "accuracy": float(accuracy_score(target, predictions)),
            "balanced_accuracy": float(balanced_accuracy_score(target, predictions)),
        }

    return (score_split,)


@app.cell
def _(DummyClassifier, LogisticRegression, RandomForestClassifier, x_train, y_train):
    candidates = {
        "most_frequent": DummyClassifier(strategy="most_frequent"),
        "logistic_regression": LogisticRegression(max_iter=1000, random_state=42),
        "random_forest": RandomForestClassifier(
            n_estimators=80, max_depth=5, random_state=42, n_jobs=1
        ),
    }
    for candidate in candidates.values():
        candidate.fit(x_train, y_train)
    return (candidates,)


@app.cell
def _(candidates, pl, score_split, x_train, x_validation, y_train, y_validation):
    comparison_rows = []
    for name, evaluated_model in candidates.items():
        training_scores = score_split(evaluated_model, x_train, y_train)
        validation_scores = score_split(evaluated_model, x_validation, y_validation)
        comparison_rows.append(
            {
                "model": name,
                "train_accuracy": training_scores["accuracy"],
                "train_balanced_accuracy": training_scores["balanced_accuracy"],
                "validation_accuracy": validation_scores["accuracy"],
                "validation_balanced_accuracy": validation_scores["balanced_accuracy"],
            }
        )
    comparison = pl.DataFrame(comparison_rows).sort("validation_balanced_accuracy", descending=True)
    return (comparison,)


@app.cell
def _(comparison, mo, px):
    mo.md(
        "## Training and validation\n\nUse the validation metric to choose one model. "
        "Inspect train-validation gaps, class balance, uncertainty, and subgroup errors. "
        "Do not inspect the test set during selection."
    )
    comparison
    px.bar(
        comparison.to_pandas(),
        x="model",
        y="validation_balanced_accuracy",
        title="Validation balanced accuracy (synthetic data)",
    )
    return


@app.cell
def _(candidates, comparison, confusion_matrix, mo, score_split, x_test, y_test):
    selected_name = comparison["model"][0]
    selected_model = candidates[selected_name]
    test_scores = score_split(selected_model, x_test, y_test)
    test_matrix = confusion_matrix(y_test, selected_model.predict(x_test))
    mo.md(
        f"""
        ## One-time test evaluation

        Selected using validation data: **{selected_name}**. Test accuracy:
        **{test_scores["accuracy"]:.3f}**; test balanced accuracy:
        **{test_scores["balanced_accuracy"]:.3f}**. Confusion matrix (true rows,
        predicted columns): `{test_matrix.tolist()}`.

        A real report also needs confidence intervals, prevalence, group-specific
        performance, threshold choice, and a plan for external validation.

        Record split IDs, leakage checks, failed models, protocol deviations,
        input hash, commit, software versions, and output paths. Separate
        exploratory comparisons from confirmatory evidence. Synthetic scores
        are demonstration values, not empirical research findings.
        """
    )
    return


if __name__ == "__main__":
    app.run()
