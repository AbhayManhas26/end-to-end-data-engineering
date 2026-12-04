import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

CSV_FILES = [
    "data/raw/customers.csv",
    "data/raw/products.csv",
    "data/raw/orders.csv",
    "data/raw/payments.csv",
    "data/raw/shipping.csv",
    "data/processed/retailx_orders_processed.csv",
]

def test_csv_data_quality():
    for file in CSV_FILES:
        path = PROJECT_ROOT / file
        assert path.exists(), f"Missing file: {file}"

        df = pd.read_csv(path)

        assert len(df) > 0
        assert df.isnull().sum().sum() == 0
        assert df.duplicated().sum() == 0