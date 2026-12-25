
import requests
import pandas as pd
from pathlib import Path

# Project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_DIR / "data" / "raw"

RAW_DIR.mkdir(parents=True, exist_ok=True)

# World Bank indicator codes
indicators = {
    "gdp_per_capita": "NY.GDP.PCAP.CD",
    "health_expenditure": "SH.XPD.CHEX.GD.ZS",
    "secondary_enrolment": "SE.SEC.ENRR",
    "urban_population": "SP.URB.TOTL.IN.ZS",
}

BASE_URL = "https://api.worldbank.org/v2/indicator/"

for name, code in indicators.items():

    print(f"\nDownloading metadata: {name} ({code})")

    url = f"{BASE_URL}{code}"

    params = {
        "format": "json"
    }

    response = requests.get(
        url,
        params=params,
        timeout=30
    )

    response.raise_for_status()

    data = response.json()

    if len(data) < 2 or not data[1]:
        print(f"No metadata returned for {code}")
        continue

    metadata = data[1][0]

    output_file = RAW_DIR / f"metadata_{name}.csv"

    pd.DataFrame([metadata]).to_csv(
        output_file,
        index=False
    )

    print(f"Saved: {output_file}")
    print(f"Indicator: {metadata.get('name')}")
    print(f"Source: {metadata.get('source', {}).get('value')}")
    print(f"Source note: {metadata.get('sourceNote')}")
    print(f"Topic: {metadata.get('topics')}")
    
print("\nMetadata collection completed.")
