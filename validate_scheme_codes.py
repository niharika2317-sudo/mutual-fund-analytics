import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
REPORT_DIR = BASE_DIR / "reports"
REPORT_DIR.mkdir(exist_ok=True)

fund_file = next(RAW_DIR.glob("*fund_master.csv"))
nav_file = next(RAW_DIR.glob("*nav_history.csv"))

fund_df = pd.read_csv(fund_file)
nav_df = pd.read_csv(nav_file)

print("FUND MASTER COLUMNS:")
print(fund_df.columns.tolist())

print("\nNAV HISTORY COLUMNS:")
print(nav_df.columns.tolist())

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
    print("\nCould not automatically identify scheme-code columns.")
    print("Please inspect the column names locally.")
else:
    fund_codes = set(
        fund_df[fund_col].dropna().astype(str).str.strip()
    )

    nav_codes = set(
        nav_df[nav_col].dropna().astype(str).str.strip()
    )

    matching = fund_codes.intersection(nav_codes)
    missing = fund_codes.difference(nav_codes)

    print("\nSCHEME CODE VALIDATION")
    print("Unique fund master codes:", len(fund_codes))
    print("Unique NAV history codes:", len(nav_codes))
    print("Matching codes:", len(matching))
    print("Missing codes:", len(missing))

    # Save aggregate report only, not individual scheme codes
    report = pd.DataFrame({
        "metric": [
            "Fund master unique codes",
            "NAV history unique codes",
            "Matching codes",
            "Missing codes"
        ],
        "count": [
            len(fund_codes),
            len(nav_codes),
            len(matching),
            len(missing)
        ]
    })

    report.to_csv(
        REPORT_DIR / "scheme_code_validation_summary.csv",
        index=False
    )

    print("\nValidation summary saved successfully.")

print("\nVALIDATION COMPLETED")
