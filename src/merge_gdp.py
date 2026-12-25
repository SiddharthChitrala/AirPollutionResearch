
import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent

MAIN_PATH = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "air_pollution_life_expectancy_2019.csv"
)

GDP_PATH = (
    PROJECT_DIR
    / "data"
    / "raw"
    / "gdp_per_capita_worldbank_2019.csv"
)

OUTPUT_PATH = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "air_pollution_life_expectancy_gdp_2019.csv"
)

# Load both datasets
main_df = pd.read_csv(MAIN_PATH)
gdp_df = pd.read_csv(GDP_PATH)

print("Original research observations:", len(main_df))
print("Downloaded GDP records:", len(gdp_df))

# Check duplicate country codes before merging
print(
    "Duplicate GDP country codes:",
    gdp_df["country_code"].duplicated().sum()
)

if gdp_df["country_code"].duplicated().any():
    raise ValueError("GDP data contains duplicate country codes.")

# Keep only GDP records matching our research dataset
# This automatically excludes unrelated regional aggregates.
merged_df = main_df.merge(
    gdp_df[["country_code", "gdp_per_capita"]],
    on="country_code",
    how="left",
    validate="one_to_one"
)

print("\n========== MERGE SUMMARY ==========")
print("Original observations:", len(main_df))
print("Observations after merge:", len(merged_df))
print("Missing GDP values:", merged_df["gdp_per_capita"].isna().sum())

print("\n========== COUNTRIES WITHOUT GDP DATA ==========")

missing_gdp = merged_df[
    merged_df["gdp_per_capita"].isna()
]

if len(missing_gdp) > 0:
    print(
        missing_gdp[["country_code", "country"]]
        .to_string(index=False)
    )
else:
    print("No missing GDP values.")

print("\n========== INDIA AND UK ==========")

print(
    merged_df[
        merged_df["country_code"].isin(["IND", "GBR"])
    ].to_string(index=False)
)

# Save the merged dataset
merged_df.to_csv(OUTPUT_PATH, index=False)

print("\nMerged dataset saved to:", OUTPUT_PATH)
print("\nMERGE COMPLETED.")
