import requests
import pandas as pd
from pathlib import Path
import time

BASE_DIR = Path(__file__).resolve().parent
RAW_DATA_DIR = BASE_DIR / "data" / "raw"
RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

SCHEMES = {
    "SBI Bluechip": 119551,
    "ICICI Bluechip": 120503,
    "Nippon Large Cap": 118632,
    "Axis Bluechip": 119092,
    "Kotak Bluechip": 120841
}

all_nav_data = []

for scheme_name, scheme_code in SCHEMES.items():
    print(f"\nFetching {scheme_name}...")

    url = f"https://api.mfapi.in/mf/{scheme_code}"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        result = response.json()

        if result.get("status") != "SUCCESS":
            print(f"API did not return SUCCESS for {scheme_name}.")
            continue

        metadata = result["meta"]
        nav_records = result["data"]

        if not nav_records:
            print(f"No NAV records found for {scheme_name}.")
            continue

        df = pd.DataFrame(nav_records)
        df["scheme_code"] = scheme_code
        df["requested_scheme"] = scheme_name
        df["actual_scheme_name"] = metadata["scheme_name"]
        df["fund_house"] = metadata["fund_house"]

        all_nav_data.append(df)

        print("Actual scheme:", metadata["scheme_name"])
        print("Records fetched:", len(df))
        print("Latest NAV date:", df.iloc[0]["date"])

    except requests.exceptions.RequestException as error:
        print(f"Network error for {scheme_name}: {error}")
    except (KeyError, ValueError) as error:
        print(f"Data error for {scheme_name}: {error}")

    time.sleep(1)

if all_nav_data:
    final_df = pd.concat(all_nav_data, ignore_index=True)

    output_file = RAW_DATA_DIR / "five_schemes_nav_history.csv"
    final_df.to_csv(output_file, index=False)

    print("\nAll available NAV records saved!")
    print("Total records:", len(final_df))
    print("Output file:", output_file)
else:
    print("\nNo NAV data was collected.")
