"""Gaussian naive Bayes template with generated demonstration data."""

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    from sklearn.datasets import make_classification
    from sklearn.metrics import classification_report, confusion_matrix
    from sklearn.model_selection import train_test_split
    from sklearn.naive_bayes import GaussianNB

    return (
        GaussianNB,
        classification_report,
        confusion_matrix,
        make_classification,
        mo,
        train_test_split,
    )


@app.cell
def _(mo):
    mo.md(
        """
        # Naive Bayes classification

        **Researcher / date / run ID:** TODO  
        **Question, positive class, predictors, deployment context:** TODO  
        **Source/version/hash, split strategy, commit, environment:** TODO

        This is a generated-data demonstration. It is not a validated classifier.
        """
    )
    return


@app.cell
def _(make_classification, mo, train_test_split):
    features, labels = make_classification(
        n_samples=240,
        n_features=4,
        n_informative=3,
        n_redundant=0,
        random_state=42,
    )
    x_train, x_test, y_train, y_test = train_test_split(
        features, labels, test_size=0.25, stratify=labels, random_state=42
    )
    mo.md(
        "## Inspect and split\n\nCheck label definitions, independence of observations, "
        "missingness, feature types, and temporal or subject-level leakage."
    )
    return x_test, x_train, y_test, y_train


@app.cell
def _(
    GaussianNB,
    classification_report,
    confusion_matrix,
    mo,
    x_test,
    x_train,
    y_test,
    y_train,
):
    model = GaussianNB().fit(x_train, y_train)
    predictions = model.predict(x_test)
    matrix = confusion_matrix(y_test, predictions)
    report = classification_report(y_test, predictions, output_dict=True, zero_division=0)
    mo.md(
        "## Evaluate\n\nGaussianNB assumes approximately Gaussian feature distributions "
        "within each class and conditional feature independence. Check these assumptions "
        "and compare to a simple baseline."
    )
    {"confusion_matrix": matrix.tolist(), "classification_report": report}
    return


@app.cell
def _(mo):
    mo.md(
        """
        ## Report and limitations

        Record class prevalence, precision/recall by class, uncertainty, calibration,
        subgroup errors, and baseline comparison. Explain violated assumptions, all
        exclusions, and limits to generalization in `docs/research-log.md`.
        """
    )
    return


if __name__ == "__main__":
    app.run()
