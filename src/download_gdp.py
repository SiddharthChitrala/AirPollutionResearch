
import requests
import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_DIR / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

INDICATOR = "NY.GDP.PCAP.CD"
YEAR = "2019"

url = (
    f"https://api.worldbank.org/v2/country/all/"
    f"indicator/{INDICATOR}"
)

params = {
    "date": YEAR,
    "format": "json",
    "per_page": 20000
}

print("Downloading GDP per capita data from the World Bank...")

response = requests.get(url, params=params, timeout=30)
response.raise_for_status()

result = response.json()

if not isinstance(result, list) or len(result) < 2 or result[1] is None:
    raise ValueError("The World Bank API returned no usable data.")

records = []

for item in result[1]:
    country_code = item.get("countryiso3code")
    value = item.get("value")

    if country_code and value is not None:
        records.append({
            "country_code": country_code,
            "country": item["country"]["value"],
            "gdp_per_capita": value,
            "year": int(item["date"])
        })

gdp_df = pd.DataFrame(records)

output_path = RAW_DIR / "gdp_per_capita_worldbank_2019.csv"
gdp_df.to_csv(output_path, index=False)

print("\n========== GDP DATA SUMMARY ==========")
print("Number of records:", len(gdp_df))
print("Missing GDP values:", gdp_df["gdp_per_capita"].isna().sum())
print("Saved to:", output_path)

print("\n========== INDIA AND UK ==========")
print(
    gdp_df[gdp_df["country_code"].isin(["IND", "GBR"])]
    .to_string(index=False)
)

print("\n========== FIRST FIVE RECORDS ==========")
print(gdp_df.head().to_string(index=False))

print("\nGDP DOWNLOAD COMPLETED.")
