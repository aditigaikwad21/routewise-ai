
import pandas as pd


# A. Overall OTP summary

def get_otp_summary(df: pd.DataFrame) -> dict:

    valid_trips = df.dropna(subset=["delay_minutes"])
    total_valid = int(len(valid_trips))

    if total_valid == 0:
        return {
            "total_valid_trips": 0,
            "on_time_trips": 0,
            "delayed_trips": 0,
            "otp_percentage": None,
            "average_delay_minutes": None
        }

    on_time = int((valid_trips["delay_minutes"] <= 5).sum())
    delayed = int((valid_trips["delay_minutes"] > 5).sum())

    return {
        "total_valid_trips": total_valid,
        "on_time_trips": on_time,
        "delayed_trips": delayed,
        "otp_percentage": float(round(on_time / total_valid * 100, 2)),
        "average_delay_minutes": float(round(
            valid_trips["delay_minutes"].mean(), 2
        ))
    }


# B. Route-wise performance

def get_route_performance(df: pd.DataFrame) -> list:

    valid_trips = df.dropna(subset=["delay_minutes"])
    result = []

    for route_id, group in valid_trips.groupby("route_id"):

        total = int(len(group))
        on_time = int((group["delay_minutes"] <= 5).sum())

        otp = float(round(on_time / total * 100, 2))
        average_delay = float(round(group["delay_minutes"].mean(), 2))

        result.append({
            "route_id": str(route_id),
            "route_name": str(group["route_name"].iloc[0]),
            "total_trips": total,
            "on_time_trips": on_time,
            "otp_percentage": otp,
            "average_delay_minutes": average_delay
        })

    return sorted(result, key=lambda x: x["otp_percentage"])


# C. Morning vs evening analysis

def get_delay_analysis(df: pd.DataFrame) -> list:

    valid_trips = df.dropna(
        subset=["delay_minutes", "scheduled_departure"]
    ).copy()

    valid_trips["departure_hour"] = (
        valid_trips["scheduled_departure"].dt.hour
    )

    valid_trips["time_period"] = valid_trips["departure_hour"].apply(
        lambda hour: "Morning" if hour < 12 else "Evening"
    )

    result = []

    for period, group in valid_trips.groupby("time_period"):

        result.append({
            "period": str(period),
            "total_trips": int(len(group)),
            "average_delay_minutes": float(round(
                group["delay_minutes"].mean(), 2
            )),
            "delayed_trips": int(
                (group["delay_minutes"] > 5).sum()
            )
        })

    return result


# D. Occupancy analysis

def get_occupancy_analysis(df: pd.DataFrame) -> dict:

    valid = df.dropna(subset=["occupancy_percentage"])

    if valid.empty:
        return {
            "valid_records": 0,
            "average_occupancy_percentage": None,
            "over_capacity_trips": 0,
            "maximum_occupancy_percentage": None
        }

    return {
        "valid_records": int(len(valid)),
        "average_occupancy_percentage": float(round(
            valid["occupancy_percentage"].mean(), 2
        )),
        "over_capacity_trips": int(
            (valid["occupancy_percentage"] > 100).sum()
        ),
        "maximum_occupancy_percentage": float(round(
            valid["occupancy_percentage"].max(), 2
        ))
    }
