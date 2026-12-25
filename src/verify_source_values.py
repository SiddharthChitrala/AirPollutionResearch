
import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent

LIFE_PATH = (
    PROJECT_DIR
    / "data"
    / "raw"
    / "life_expectancy_worldbank.csv"
)

PM25_PATH = (
    PROJECT_DIR
    / "data"
    / "raw"
    / "pm25_worldbank.csv"
)

life_df = pd.read_csv(LIFE_PATH, skiprows=4)
pm25_df = pd.read_csv(PM25_PATH, skiprows=4)

countries = [
    "Central African Republic",
    "Nigeria",
    "Chad",
    "Qatar",
    "Greenland"
]

print("\n========== ORIGINAL WORLD BANK VALUES ==========")

for country in countries:

    life_record = life_df[
        life_df["Country Name"] == country
    ]

    pm25_record = pm25_df[
        pm25_df["Country Name"] == country
    ]

    print(f"\nCOUNTRY: {country}")

    if not life_record.empty:
        print(
            "Life expectancy 2019:",
            life_record.iloc[0]["2019"]
        )
        print(
            "Country code:",
            life_record.iloc[0]["Country Code"]
        )
    else:
        print("Life expectancy record not found.")

    if not pm25_record.empty:
        print(
            "PM2.5 2019:",
            pm25_record.iloc[0]["2019"]
        )
    else:
        print("PM2.5 record not found.")

print("\nSOURCE VALUE VERIFICATION COMPLETED.")
