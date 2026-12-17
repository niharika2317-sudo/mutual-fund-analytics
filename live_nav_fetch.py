
import requests
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
RAW_DATA_DIR = BASE_DIR / "data" / "raw"
RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

SCHEME_CODE = 125497

url = f"https://api.mfapi.in/mf/{SCHEME_CODE}"

print("Fetching HDFC Top 100 NAV data...")

try:
    response = requests.get(url, timeout=30)
    response.raise_for_status()

    result = response.json()

    if result.get("status") != "SUCCESS":
        raise ValueError("API did not return SUCCESS status.")

    metadata = result["meta"]
    nav_data = result["data"]

    if not nav_data:
        raise ValueError("No NAV records were returned.")

    print("\nScheme:", metadata["scheme_name"])
    print("Fund house:", metadata["fund_house"])
    print("Scheme code:", metadata["scheme_code"])
    print("Latest NAV date:", nav_data[0]["date"])
    print("Latest NAV:", nav_data[0]["nav"])
    print("Total NAV records:", len(nav_data))

    df = pd.DataFrame(nav_data)
    df["scheme_code"] = metadata["scheme_code"]
    df["scheme_name"] = metadata["scheme_name"]
    df["fund_house"] = metadata["fund_house"]

    output_file = RAW_DATA_DIR / "hdfc_top_100_live_nav.csv"
    df.to_csv(output_file, index=False)

    print("\nNAV data saved successfully!")
    print("File:", output_file)

except requests.exceptions.RequestException as error:
    print("Network/API error:", error)

except (KeyError, ValueError) as error:
    print("Data validation error:", error)
