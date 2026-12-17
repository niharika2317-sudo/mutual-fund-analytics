
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

RAW_DATA_DIR = BASE_DIR / "data" / "raw"

csv_files = sorted(RAW_DATA_DIR.glob("*.csv"))

print("=" * 70)
print("MUTUAL FUND ANALYTICS - DATA INGESTION")
print("=" * 70)

print(f"\nTotal CSV files found: {len(csv_files)}")

if len(csv_files) != 10:
    print("WARNING: Expected 10 CSV files.")
 
for file in csv_files:

    print("\n" + "=" * 70)
    print(f"DATASET: {file.name}")
    print("=" * 70)

    try:
        df = pd.read_csv(file)

        print("\nSHAPE:")
        print(df.shape)

        print("\nDATA TYPES:")
        print(df.dtypes)

        print("\nFIRST FIVE ROWS:")
        print(df.head())

        print("\nMISSING VALUES:")
        print(df.isnull().sum())

        print("\nDUPLICATE ROWS:")
        print(df.duplicated().sum())

    except Exception as e:
        print(f"ERROR loading {file.name}: {e}")

print("\n" + "=" * 70)
print("DATA INGESTION COMPLETED")
print("=" * 70)
