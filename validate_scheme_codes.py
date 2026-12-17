
import pandas as pd
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(exist_ok=True)

# Locate source datasets
fund_file = next(RAW_DIR.glob("*fund_master.csv"))
nav_file = RAW_DIR / "1788499983331-4389156d-02_nav_history.csv"

if not nav_file.exists():
    raise FileNotFoundError("Original NAV history file not found.")

# Load datasets locally
fund_df = pd.read_csv(fund_file)
nav_df = pd.read_csv(nav_file)

# Identify scheme-code columns
def find_scheme_column(df):
    possible_names = [
        "scheme_code",
        "scheme code",
        "amfi_code",
        "amfi code"
    ]

    for column in df.columns:
        if column.strip().lower() in possible_names:
            return column

    return None


fund_col = find_scheme_column(fund_df)
nav_col = find_scheme_column(nav_df)

if fund_col is None or nav_col is None:
    raise ValueError(
        "Could not identify scheme-code columns. "
        "Check column names locally."
    )

# Clean and compare scheme codes
fund_codes = set(
    fund_df[fund_col].dropna().astype(str).str.strip()
)

nav_codes = set(
    nav_df[nav_col].dropna().astype(str).str.strip()
)

matching = fund_codes.intersection(nav_codes)
missing = fund_codes.difference(nav_codes)

# Print aggregate validation results
print("=" * 55)
print("AMFI SCHEME CODE VALIDATION")
print("=" * 55)

print("Unique fund master codes:", len(fund_codes))
print("Unique NAV history codes:", len(nav_codes))
print("Matching codes:", len(matching))
print("Missing codes:", len(missing))

if len(missing) == 0:
    print("\nRESULT: All fund master codes exist in NAV history.")
else:
    print("\nRESULT: Some fund master codes are missing from NAV history.")

# Create aggregate data quality summary
report = pd.DataFrame({
    "metric": [
        "Fund master unique codes",
        "NAV history unique codes",
        "Matching codes",
        "Missing codes",
        "All codes matched"
    ],
    "count": [
        len(fund_codes),
        len(nav_codes),
        len(matching),
        len(missing),
        int(len(missing) == 0)
    ]
})

report.to_csv(
    REPORT_DIR / "scheme_code_validation_summary.csv",
    index=False
)

print("\nDATA QUALITY SUMMARY")
print("Scheme-code validation completed.")
print("Missing scheme codes:", len(missing))
print("All codes matched:", len(missing) == 0)

print("\nValidation summary saved successfully.")
print("VALIDATION COMPLETED")
