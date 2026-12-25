
import pandas as pd
import numpy as np
from pathlib import Path
from datetime import date

# -----------------------------------------
# 1. Load input datasets
# -----------------------------------------

gdp_path = Path(
    "data/processed/air_pollution_life_expectancy_gdp_2019.csv"
)

additional_path = Path(
    "data/raw/additional_variables_2019.csv"
)

df = pd.read_csv(gdp_path)
additional = pd.read_csv(additional_path)

report = []

def record(text=""):
    print(text)
    report.append(str(text))

record("AIR POLLUTION RESEARCH: DATA QUALITY AUDIT")
record(f"Audit date: {date.today()}")
record("Study year: 2019")
record()

# -----------------------------------------
# 2. Check dataset dimensions
# -----------------------------------------

record("========== INPUT DATASETS ==========")
record(f"GDP research dataset: {df.shape}")
record(f"Additional variables dataset: {additional.shape}")

# -----------------------------------------
# 3. Check required columns
# -----------------------------------------

required_gdp = [
    "country_code",
    "country",
    "pm25",
    "life_expectancy",
    "gdp_per_capita"
]

required_additional = [
    "country_code",
    "health_expenditure_pct_gdp",
    "secondary_enrolment",
    "urban_population_pct"
]

for column in required_gdp:
    if column not in df.columns:
        raise ValueError(f"Missing required GDP dataset column: {column}")

for column in required_additional:
    if column not in additional.columns:
        raise ValueError(
            f"Missing required additional dataset column: {column}"
        )

record("\nAll required columns are present.")

# -----------------------------------------
# 4. Duplicate checks
# -----------------------------------------

record("\n========== DUPLICATE CHECKS ==========")

record(
    "GDP dataset duplicate country codes: "
    + str(df["country_code"].duplicated().sum())
)

record(
    "Additional dataset duplicate country codes: "
    + str(additional["country_code"].duplicated().sum())
)

if df["country_code"].duplicated().any():
    raise ValueError("Duplicate codes in GDP dataset.")

if additional["country_code"].duplicated().any():
    raise ValueError("Duplicate codes in additional dataset.")

# -----------------------------------------
# 5. Missing-value checks
# -----------------------------------------

record("\n========== MISSING VALUES: GDP DATASET ==========")
record(df[required_gdp].isna().sum().to_string())

record("\n========== MISSING VALUES: ADDITIONAL DATASET ==========")
record(additional[required_additional].isna().sum().to_string())

# -----------------------------------------
# 6. Merge datasets
# -----------------------------------------

merged = df.merge(
    additional,
    on="country_code",
    how="left",
    validate="one_to_one",
    indicator=True
)

record("\n========== MERGE CHECK ==========")
record(f"Rows before merge: {len(df)}")
record(f"Rows after merge: {len(merged)}")
record(f"Unmatched research records: {(merged['_merge'] != 'both').sum()}")

# -----------------------------------------
# 7. Reconstruct complete-case sample
# -----------------------------------------

nonmissing_gdp = merged["gdp_per_capita"].dropna()
if (nonmissing_gdp <= 0).any():
    raise ValueError("GDP per capita must be positive before log transformation.")

merged["log_gdp"] = np.log(merged["gdp_per_capita"])

analysis_columns = [
    "life_expectancy",
    "pm25",
    "log_gdp",
    "health_expenditure_pct_gdp",
    "urban_population_pct"
]

complete = merged.dropna(subset=analysis_columns).copy()

record("\n========== FINAL ANALYSIS SAMPLE ==========")
record(f"Original research records: {len(df)}")
record(f"Complete observations: {len(complete)}")
record(f"Excluded observations: {len(df) - len(complete)}")

# -----------------------------------------
# 8. Variable range checks
# -----------------------------------------

record("\n========== VARIABLE RANGES: FULL RESEARCH SAMPLE ==========")

research_variables = [
    "pm25",
    "life_expectancy",
    "gdp_per_capita",
    "health_expenditure_pct_gdp",
    "secondary_enrolment",
    "urban_population_pct",
]

for column in research_variables:
    values = merged[column].dropna()
    record(
        f"{column}: minimum={values.min():.4f}, "
        f"maximum={values.max():.4f}, available={len(values)}"
    )

record("\n========== VARIABLE RANGES: EXTENDED COMPLETE-CASE SAMPLE ==========")

for column in analysis_columns:
    record(
        f"{column}: minimum={complete[column].min():.4f}, "
        f"maximum={complete[column].max():.4f}"
    )

# -----------------------------------------
# 9. India and UK verification
# -----------------------------------------

record("\n========== INDIA AND UK ==========")

selected = complete[
    complete["country_code"].isin(["IND", "GBR"])
]

record(
    selected[
        [
            "country_code",
            "country",
            "pm25",
            "life_expectancy",
            "gdp_per_capita",
            "health_expenditure_pct_gdp",
            "urban_population_pct"
        ]
    ].to_string(index=False)
)

if set(selected["country_code"]) != {"IND", "GBR"}:
    record("WARNING: India or UK is missing from the complete sample.")

# -----------------------------------------
# 10. Save audit report
# -----------------------------------------

output_path = Path("results/data_quality_audit.txt")
output_path.parent.mkdir(parents=True, exist_ok=True)

output_path.write_text(
    "\n".join(report),
    encoding="utf-8"
)

print(f"\nAudit report saved: {output_path}")
