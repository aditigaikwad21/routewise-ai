
from src.data_loader import load_operations_data
from src.data_cleaner import clean_operations_data


def test_data_cleaning():

    raw_df = load_operations_data(
        "data/raw/cityflo_ops_export.csv"
    )

    cleaned_df, report = clean_operations_data(raw_df)

    assert len(cleaned_df) == 70
    assert report["duplicate_records"] == 1
    assert report["missing_arrival_timestamps"] == 1
    assert report["invalid_arrival_timestamps"] == 1
    assert report["invalid_occupancy_values"] == 1

    assert cleaned_df["trip_id"].is_unique
