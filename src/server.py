
from pathlib import Path

from mcp.server import MCPServer

from src.data_loader import load_operations_data
from src.data_cleaner import clean_operations_data

from src.analytics import (
    get_otp_summary as get_otp_summary_data,
    get_route_performance as get_route_performance_data,
    get_delay_analysis as get_delay_analysis_data,
    get_occupancy_analysis as get_occupancy_analysis_data,
)

# Create MCP server
mcp = MCPServer("RouteWise AI")

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_ROOT / "data" / "raw" / "cityflo_ops_export.csv"


def get_cleaned_data():
    """Load and clean operations data."""
    raw_df = load_operations_data(str(DATA_FILE))
    cleaned_df, quality_report = clean_operations_data(raw_df)
    return cleaned_df, quality_report


@mcp.tool()
def get_data_quality_report() -> dict:
    """
    Report data quality issues in the raw operations dataset.

    Includes original and unique record counts, duplicates,
    missing or invalid arrival timestamps, invalid occupancy
    values, and impossible over-capacity records.
    """
    _, quality_report = get_cleaned_data()
    return quality_report


@mcp.tool()
def get_otp_summary() -> dict:
    """
    Calculate overall on-time performance.

    A trip is considered on time if it arrives no more
    than 5 minutes after its scheduled arrival.

    Trips with missing or invalid arrival timestamps
    are excluded from the calculation.

    Returns total valid trips, on-time trips,
    delayed trips, OTP percentage, and average delay.
    """
    cleaned_df, _ = get_cleaned_data()
    return get_otp_summary_data(cleaned_df)


@mcp.tool()
def get_route_performance() -> list:
    """
    Compare on-time performance across all routes.

    Returns each route's total valid trips, on-time trips,
    OTP percentage, and average arrival delay.

    Results are sorted from lowest OTP to highest OTP,
    highlighting the worst-performing routes first.
    """
    cleaned_df, _ = get_cleaned_data()
    return get_route_performance_data(cleaned_df)


@mcp.tool()
def get_delay_analysis() -> list:
    """
    Analyze arrival delays by time of day.

    Groups trips into Morning and Evening periods
    based on scheduled departure time.

    Returns total trips, average delay in minutes,
    and number of delayed trips for each period.

    A trip is delayed when arrival is more than
    5 minutes after scheduled arrival.
    """
    cleaned_df, _ = get_cleaned_data()
    return get_delay_analysis_data(cleaned_df)


@mcp.tool()
def get_occupancy_analysis() -> dict:
    """
    Analyze passenger occupancy across trips.

    Returns the number of valid occupancy records,
    average occupancy percentage, number of over-capacity
    trips, and maximum occupancy percentage.

    Occupancy above 100% indicates a trip exceeded
    its vehicle capacity.
    """
    cleaned_df, _ = get_cleaned_data()
    return get_occupancy_analysis_data(cleaned_df)


if __name__ == "__main__":
    mcp.run()
