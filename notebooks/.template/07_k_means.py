"""K-means clustering template with generated demonstration data."""

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import plotly.express as px
    from sklearn.cluster import KMeans
    from sklearn.datasets import make_blobs
    from sklearn.metrics import silhouette_score
    from sklearn.preprocessing import StandardScaler

    return KMeans, StandardScaler, make_blobs, mo, px, silhouette_score


@app.cell
def _(mo):
    mo.md(
        """
        # K-means clustering

        **Researcher / date / run ID:** TODO  
        **Question, unit of observation, features, distance rationale:** TODO  
        **Source/version/hash, preprocessing, k selection rule, commit, environment:** TODO

        Generated blobs below are synthetic; their clusters are construction artifacts.
        """
    )
    return


@app.cell
def _(make_blobs, mo):
    features, _reference_labels = make_blobs(
        n_samples=180, centers=3, cluster_std=1.1, random_state=42
    )
    mo.md(
        "## Inspect\n\nCheck feature units, missingness, outliers, and whether "
        "Euclidean distance is meaningful. Do not use target labels to choose clusters."
    )
    return (features,)


@app.cell
def _(KMeans, StandardScaler, features, mo, px, silhouette_score):
    scaled = StandardScaler().fit_transform(features)
    chosen_k = 3  # Demonstration only; choose k with a documented study rule.
    candidates = []
    for candidate_k in range(2, 6):
        candidate = KMeans(n_clusters=candidate_k, n_init=10, random_state=42).fit(scaled)
        candidates.append(
            {
                "k": candidate_k,
                "inertia": round(candidate.inertia_, 2),
                "silhouette": round(silhouette_score(scaled, candidate.labels_), 3),
            }
        )
    model = KMeans(n_clusters=chosen_k, n_init=10, random_state=42).fit(scaled)
    score = silhouette_score(scaled, model.labels_)
    mo.md(
        f"## Fit and assess\n\nIllustrative k: **{chosen_k}**; silhouette score: "
        f"**{score:.3f}**. Candidate inertia and silhouette values: `{candidates}`. "
        "Choose k using a documented rule and assess stability before interpretation."
    )
    px.scatter(x=features[:, 0], y=features[:, 1], color=model.labels_.astype(str))
    return


@app.cell
def _(mo):
    mo.md(
        """
        ## Interpret and report

        Describe cluster sizes and profiles using original units. Test sensitivity to
        scaling, seeds, k, outliers, and alternate algorithms. Clusters are descriptive,
        not validated classes. Record all choices and limitations in `docs/research-log.md`.
        """
    )
    return


if __name__ == "__main__":
    app.run()
