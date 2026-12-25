
import pandas as pd
from pathlib import Path

# =====================================
# 1. PROJECT PATHS
# =====================================

PROJECT_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_DIR / "data" / "raw"
PROCESSED_DIR = PROJECT_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# =====================================
# 2. LOAD DATASETS
# =====================================

pm25 = pd.read_csv(
    RAW_DIR / "pm25_worldbank.csv",
    skiprows=4
)

life = pd.read_csv(
    RAW_DIR / "life_expectancy_worldbank.csv",
    skiprows=4
)

print("Original PM2.5 rows:", len(pm25))
print("Original life expectancy rows:", len(life))

# =====================================
# 3. EXTRACT 2019 DATA
# =====================================

pm25_2019 = pm25[
    ["Country Name", "Country Code", "2019"]
].copy()

life_2019 = life[
    ["Country Name", "Country Code", "2019"]
].copy()

# Rename columns
pm25_2019 = pm25_2019.rename(
    columns={
        "Country Name": "country",
        "Country Code": "country_code",
        "2019": "pm25"
    }
)

life_2019 = life_2019.rename(
    columns={
        "Country Name": "country_life",
        "Country Code": "country_code",
        "2019": "life_expectancy"
    }
)

# =====================================
# 4. REMOVE MISSING VALUES
# =====================================

pm25_2019 = pm25_2019.dropna(
    subset=["country_code", "pm25"]
)

life_2019 = life_2019.dropna(
    subset=["country_code", "life_expectancy"]
)

# =====================================
# 5. REMOVE WORLD BANK AGGREGATES
# =====================================

# Actual country codes are normally three
# uppercase letters. World Bank aggregates
# also have three-letter codes, so use the
# metadata's aggregate classification.

country_metadata = pd.read_csv(
    RAW_DIR /
    "API_EN.ATM.PM25.MC.M3_DS2_en_csv_v2_12701" /
    "Metadata_Country_API_EN.ATM.PM25.MC.M3_DS2_en_csv_v2_12701.csv",
    skiprows=0
)

# Inspect metadata columns
print("\nMetadata columns:")
print(country_metadata.columns.tolist())

# Keep only countries, not regional aggregates
country_metadata = country_metadata[
    country_metadata["Region"].notna()
]

valid_codes = country_metadata["Country Code"].dropna().unique()

pm25_2019 = pm25_2019[
    pm25_2019["country_code"].isin(valid_codes)
]

life_2019 = life_2019[
    life_2019["country_code"].isin(valid_codes)
]

# =====================================
# 6. CHECK DUPLICATES
# =====================================

print("\nPM2.5 duplicate codes:",
      pm25_2019["country_code"].duplicated().sum())

print("Life expectancy duplicate codes:",
      life_2019["country_code"].duplicated().sum())

# =====================================
# 7. MERGE DATASETS
# =====================================

merged = pd.merge(
    pm25_2019,
    life_2019[["country_code", "life_expectancy"]],
    on="country_code",
    how="inner",
    validate="one_to_one"
)

# =====================================
# 8. FINAL DATASET
# =====================================

merged = merged[
    ["country_code", "country", "pm25", "life_expectancy"]
]

merged = merged.sort_values("country")

# =====================================
# 9. VALIDATION
# =====================================

print("\n========== FINAL DATASET ==========")

print("Total countries:", len(merged))

print("\nMissing values:")
print(merged.isnull().sum())

print("\nIndia and UK:")
print(
    merged[
        merged["country_code"].isin(["IND", "GBR"])
    ].to_string(index=False)
)

print("\nDescriptive statistics:")
print(
    merged[["pm25", "life_expectancy"]].describe()
)

# =====================================
# 10. SAVE DATASET
# =====================================

output_path = (
    PROCESSED_DIR /
    "air_pollution_life_expectancy_2019.csv"
)

merged.to_csv(output_path, index=False)

print("\nSaved dataset:", output_path)
print("\nData preparation completed.")
