
import time
import requests
import pandas as pd
from pathlib import Path

SCHEMES = {
    "SBI Large Cap": {
        "code": 119598,
        "expected_name": "SBI Large Cap",
    },
    "ICICI Prudential Large Cap": {
        "code": 120586,
        "expected_name": "ICICI Prudential Large Cap",
    },
    "Nippon India Large Cap": {
        "code": 118632,
        "expected_name": "Nippon India Large Cap",
    },
    "Axis Large Cap": {
        "code": 120465,
        "expected_name": "Axis Large Cap",
    },
    "Kotak Large Cap": {
        "code": 120152,
        "expected_name": "Kotak Large Cap",
    },
}

OUTPUT_DIR = Path("data/raw")
OUTPUT_FILE = OUTPUT_DIR / "five_schemes_nav_history_verified.csv"

all_records = []

for fund, details in SCHEMES.items():
    code = details["code"]
    expected = details["expected_name"].lower()

    print(f"\nFetching: {fund}")

    try:
        response = requests.get(
            f"https://api.mfapi.in/mf/{code}",
            timeout=30
        )
        response.raise_for_status()
        result = response.json()

        metadata = result.get("meta", {})
        actual_name = metadata.get("scheme_name", "")
        actual_lower = actual_name.lower()

        if expected not in actual_lower:
            raise ValueError("Scheme name did not match expected fund.")

        if "direct" not in actual_lower or "growth" not in actual_lower:
            raise ValueError("Scheme is not identified as Direct Growth.")

        nav_records = result.get("data", [])

        if not nav_records:
            raise ValueError("No NAV records returned.")

        for record in nav_records:
            all_records.append({
                "scheme_code": code,
                "scheme_name": actual_name,
                "date": record.get("date"),
                "nav": record.get("nav"),
            })

        print("Verified and fetched successfully.")
        print("Records received:", len(nav_records))

    except (requests.exceptions.RequestException, ValueError, KeyError) as error:
        print("Could not complete this fund:", type(error).__name__)
        raise

    time.sleep(0.5)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.DataFrame(all_records)
df["nav"] = pd.to_numeric(df["nav"], errors="coerce")
df.to_csv(OUTPUT_FILE, index=False)

print("\nAll five funds processed.")
print("Total records:", len(df))
print("Output saved to:", OUTPUT_FILE)
