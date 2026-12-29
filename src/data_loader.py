
import pandas as pd
from pathlib import Path


def load_operations_data(file_path: str) -> pd.DataFrame:
    """
    Load the raw Cityflo operations CSV.

    Args:
        file_path: Path to the raw CSV file.

    Returns:
        Pandas DataFrame containing raw trip records.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(
            f"Operations file not found: {file_path}"
        )

    if path.suffix.lower() != ".csv":
        raise ValueError("Only CSV files are supported.")

    df = pd.read_csv(path)

    if df.empty:
        raise ValueError("Operations dataset is empty.")

    return df
