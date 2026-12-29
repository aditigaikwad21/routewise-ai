
import pandas as pd


REQUIRED_COLUMNS = [
    "trip_id",
    "service_date",
    "route_id",
    "route_name",
    "bus_id",
    "scheduled_departure",
    "actual_departure",
    "scheduled_arrival",
    "actual_arrival",
    "occupancy",
    "capacity",
    "delay_reason",
    "source_note"
]


def clean_operations_data(df: pd.DataFrame):

    # 1. Validate required columns
    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    cleaned_df = df.copy()

    original_count = len(cleaned_df)

    # 2. Detect duplicate trip IDs
    duplicate_count = int(
        cleaned_df.duplicated(
            subset=["trip_id"]
        ).sum()
    )

    # Keep the first occurrence of each trip
    cleaned_df = cleaned_df.drop_duplicates(
        subset=["trip_id"],
        keep="first"
    ).copy()

    # 3. Parse timestamps
    timestamp_columns = [
        "scheduled_departure",
        "actual_departure",
        "scheduled_arrival",
        "actual_arrival"
    ]

    for col in timestamp_columns:
        cleaned_df[col] = pd.to_datetime(
            cleaned_df[col],
            errors="coerce"
        )

    # 4. Detect missing and invalid arrival timestamps
    actual_arrival_missing = (
        cleaned_df["actual_arrival"].isna()
        & cleaned_df["actual_arrival"].isnull()
    )

    # The original values are needed to distinguish
    # missing timestamps from invalid timestamps.
    # Re-read the original data for this classification.
    original_unique = df.drop_duplicates(
        subset=["trip_id"],
        keep="first"
    ).copy()

    raw_arrivals = original_unique["actual_arrival"]

    missing_arrival_count = int(
        raw_arrivals.isna().sum()
    )

    invalid_arrival_count = int(
        (
            raw_arrivals.notna()
            & pd.to_datetime(
                raw_arrivals,
                errors="coerce"
            ).isna()
        ).sum()
    )

    # 5. Convert occupancy and capacity to numeric
    raw_occupancy = cleaned_df["occupancy"].copy()

    cleaned_df["occupancy"] = pd.to_numeric(
        cleaned_df["occupancy"],
        errors="coerce"
    )

    cleaned_df["capacity"] = pd.to_numeric(
        cleaned_df["capacity"],
        errors="coerce"
    )

    invalid_occupancy_count = int(
        (
            raw_occupancy.notna()
            & cleaned_df["occupancy"].isna()
        ).sum()
    )

    # 6. Identify impossible occupancy values
    impossible_occupancy_count = int(
        (
            (cleaned_df["occupancy"] < 0)
            | (
                cleaned_df["capacity"].notna()
                & (
                    cleaned_df["occupancy"]
                    > cleaned_df["capacity"]
                )
            )
        ).fillna(False).sum()
    )

    # 7. Calculate delay in minutes
    cleaned_df["delay_minutes"] = (
        (
            cleaned_df["actual_arrival"]
            - cleaned_df["scheduled_arrival"]
        ).dt.total_seconds() / 60
    )

    # 8. Calculate occupancy percentage
    cleaned_df["occupancy_percentage"] = (
        cleaned_df["occupancy"]
        / cleaned_df["capacity"]
        * 100
    ).where(cleaned_df["capacity"] > 0)

    # 9. Create audit report
    quality_report = {
        "original_records": original_count,
        "duplicate_records": duplicate_count,
        "unique_records": len(cleaned_df),
        "missing_arrival_timestamps": missing_arrival_count,
        "invalid_arrival_timestamps": invalid_arrival_count,
        "invalid_occupancy_values": invalid_occupancy_count,
        "impossible_occupancy_records": impossible_occupancy_count
    }

    return cleaned_df, quality_report
