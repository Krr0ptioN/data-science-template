from pathlib import Path

import polars as pl


def test_committed_sample_is_valid_for_eda_demo() -> None:
    sample = Path(__file__).resolve().parents[1] / "data/sample/observations.csv"
    data = pl.read_csv(sample)

    assert data.height == 12
    assert data["participant_id"].n_unique() == data.height
    assert set(data["group"].unique()) == {"control", "treatment"}
    assert data.null_count().sum_horizontal().item() == 0
