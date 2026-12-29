
import pandas as pd

file_path = "data/raw/cityflo_ops_export.csv"

df = pd.read_csv(file_path)

print("\n--- FIRST FIVE RECORDS ---")
print(df.head())

print("\n--- DATASET INFORMATION ---")
print(df.info())

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- DUPLICATE RECORDS ---")
print(df.duplicated(subset=["trip_id"]).sum())

print("\n--- OCCUPANCY VALUES ---")
print(df["occupancy"].value_counts(dropna=False))

print("\n--- ARRIVAL TIMESTAMPS ---")
print(df["actual_arrival"].tail(10))
