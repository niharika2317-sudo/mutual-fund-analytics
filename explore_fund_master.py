
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
file_path = BASE_DIR / "data" / "raw" / "1788499983024-b042c300-01_fund_master.csv"

df = pd.read_csv(file_path)

print("=" * 60)
print("FUND MASTER DATA EXPLORATION")
print("=" * 60)

print("\n1. DATASET SHAPE")
print(df.shape)

print("\n2. COLUMN NAMES")
print(df.columns.tolist())

print("\n3. REQUIRED FIELD EXPLORATION")

for column in df.columns:
    column_name = column.lower().replace("_", " ").strip()

    if "fund house" in column_name or "amc" in column_name:
        print("\nFUND HOUSES:")
        print(df[column].dropna().unique())

    elif "sub categor" in column_name:
        print("\nSUB-CATEGORIES:")
        print(df[column].dropna().unique())

    elif "categor" in column_name:
        print("\nCATEGORIES:")
        print(df[column].dropna().unique())

    elif "risk" in column_name:
        print("\nRISK GRADES:")
        print(df[column].dropna().unique())

print("\n4. UNIQUE FUND HOUSES")
for value in df.iloc[:, 0].dropna().unique():
    print(value)

print("\n5. UNIQUE VALUES IN EACH COLUMN")
for column in df.columns:
    print(f"\n{column}:")
    print("Unique count:", df[column].nunique())
    if df[column].nunique() <= 30:
        print(df[column].dropna().unique())

print("\n6. MISSING VALUES")
print(df.isnull().sum())

print("\n7. DUPLICATE ROWS")
print(df.duplicated().sum())

print("\nEXPLORATION COMPLETED")
