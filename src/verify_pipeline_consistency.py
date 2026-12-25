
from pathlib import Path

import numpy as np
import pandas as pd

# =========================================================
# 1. PROJECT PATHS
# =========================================================

ROOT = Path(__file__).resolve().parent.parent

AUDITED_FILE = ROOT / "results" / "independent_research_dataset.csv"
GDP_FILE = ROOT / "data" / "processed" / "air_pollution_life_expectancy_gdp_2019.csv"
ADDITIONAL_FILE = ROOT / "data" / "raw" / "additional_variables_2019.csv"

for file in [AUDITED_FILE, GDP_FILE, ADDITIONAL_FILE]:
    if not file.exists():
        raise FileNotFoundError(f"Required file missing: {file}")

# =========================================================
# 2. LOAD THE TWO DATASET VERSIONS
# =========================================================

audited = pd.read_csv(AUDITED_FILE)
gdp = pd.read_csv(GDP_FILE)
additional = pd.read_csv(ADDITIONAL_FILE)

# Reconstruct the dataset used by the older diagnostic scripts.
reconstructed = gdp.merge(
    additional[
        [
            "country_code",
            "health_expenditure_pct_gdp",
            "secondary_enrolment",
            "urban_population_pct",
        ]
    ],
    on="country_code",
    how="left",
    validate="one_to_one",
)

# =========================================================
# 3. CHECK RECORD COUNTS AND COUNTRY IDENTIFIERS
# =========================================================

print("=" * 65)
print("PIPELINE DATASET CONSISTENCY VERIFICATION")
print("=" * 65)

print("Audited dataset shape:", audited.shape)
print("Reconstructed dataset shape:", reconstructed.shape)

if len(audited) != 200 or len(reconstructed) != 200:
    raise ValueError("Expected exactly 200 records in both datasets.")

if audited["country_code"].duplicated().any():
    raise ValueError("Duplicate country codes in audited dataset.")

if reconstructed["country_code"].duplicated().any():
    raise ValueError("Duplicate country codes in reconstructed dataset.")

audited_codes = set(audited["country_code"])
reconstructed_codes = set(reconstructed["country_code"])

if audited_codes != reconstructed_codes:
    raise ValueError("Country-code records do not match.")

print("[PASS] Both datasets contain the same 200 unique records.")

# =========================================================
# 4. COMPARE ALL RESEARCH VARIABLES
# =========================================================

columns_to_compare = [
    "country",
    "pm25",
    "life_expectancy",
    "gdp_per_capita",
    "health_expenditure_pct_gdp",
    "secondary_enrolment",
    "urban_population_pct",
]

audited_sorted = audited.set_index("country_code").sort_index()
reconstructed_sorted = reconstructed.set_index(
    "country_code"
).sort_index()

for column in columns_to_compare:

    if column not in audited_sorted.columns:
        raise ValueError(f"Missing audited column: {column}")

    if column not in reconstructed_sorted.columns:
        raise ValueError(f"Missing reconstructed column: {column}")

    left = audited_sorted[column]
    right = reconstructed_sorted[column]

    if pd.api.types.is_numeric_dtype(left):
        matches = np.isclose(
            left.to_numpy(dtype=float),
            right.to_numpy(dtype=float),
            rtol=1e-10,
            atol=1e-10,
            equal_nan=True,
        )
    else:
        matches = (
            left.fillna("<MISSING>").astype(str).to_numpy()
            == right.fillna("<MISSING>").astype(str).to_numpy()
        )

    if not matches.all():
        raise ValueError(
            f"Dataset values differ in column: {column}"
        )

    print(f"[PASS] Values match: {column}")

# =========================================================
# 5. VERIFY THE COMMON COMPLETE-CASE SAMPLE
# =========================================================

required = [
    "pm25",
    "life_expectancy",
    "gdp_per_capita",
    "health_expenditure_pct_gdp",
    "urban_population_pct",
]

audited_complete = audited.dropna(subset=required)
reconstructed_complete = reconstructed.dropna(subset=required)

audited_sample = set(audited_complete["country_code"])
reconstructed_sample = set(reconstructed_complete["country_code"])

if audited_sample != reconstructed_sample:
    raise ValueError("Complete-case country samples do not match.")

if len(audited_complete) != 189:
    raise ValueError(
        f"Expected 189 complete cases; found {len(audited_complete)}."
    )

if (audited_complete["gdp_per_capita"] <= 0).any():
    raise ValueError("Non-positive GDP value found before log transformation.")

print("\nComplete cases in audited dataset:", len(audited_complete))
print("Complete cases in reconstructed dataset:", len(reconstructed_complete))

print("[PASS] Both approaches use the same 189 complete cases.")
print("[PASS] GDP values are positive before log transformation.")

print("\n" + "=" * 65)
print("PIPELINE CONSISTENCY VERIFICATION PASSED")
print("=" * 65)
