
from src.data_loader import load_operations_data
from src.data_cleaner import clean_operations_data

from src.analytics import (
    get_otp_summary,
    get_route_performance,
    get_delay_analysis,
    get_occupancy_analysis
)

# Load raw data
raw_df = load_operations_data(
    "data/raw/cityflo_ops_export.csv"
)

# Clean data
cleaned_df, quality_report = clean_operations_data(
    raw_df
)

# Save cleaned data
cleaned_df.to_csv(
    "data/processed/cleaned_operations.csv",
    index=False
)

print("\n========== DATA QUALITY ==========")
print(quality_report)

print("\n========== OVERALL OTP ==========")
print(get_otp_summary(cleaned_df))

print("\n========== ROUTE PERFORMANCE ==========")
for route in get_route_performance(cleaned_df):
    print(route)

print("\n========== DELAY ANALYSIS ==========")
for period in get_delay_analysis(cleaned_df):
    print(period)

print("\n========== OCCUPANCY ANALYSIS ==========")
print(get_occupancy_analysis(cleaned_df))
