
from src.data_loader import load_operations_data
from src.data_cleaner import clean_operations_data

from src.analytics import (
    get_otp_summary,
    get_route_performance,
    get_occupancy_analysis
)


def get_clean_data():

    raw = load_operations_data(
        "data/raw/cityflo_ops_export.csv"
    )

    cleaned, _ = clean_operations_data(raw)

    return cleaned


def test_otp_summary():

    df = get_clean_data()

    result = get_otp_summary(df)

    assert result["total_valid_trips"] == 68
    assert result["on_time_trips"] + result["delayed_trips"] == 68
    assert 0 <= result["otp_percentage"] <= 100


def test_route_performance():

    df = get_clean_data()

    result = get_route_performance(df)

    assert len(result) == 5

    assert result == sorted(
        result,
        key=lambda x: x["otp_percentage"]
    )


def test_occupancy():

    df = get_clean_data()

    result = get_occupancy_analysis(df)

    assert result["valid_records"] == 69
    assert result["over_capacity_trips"] >= 0
