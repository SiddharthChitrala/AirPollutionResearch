
import pandas as pd
import numpy as np
from pathlib import Path
from datetime import datetime

# =========================================================
# 1. PROJECT PATHS
# =========================================================

PROJECT_DIR = Path(__file__).resolve().parent.parent
PROCESSED_DIR = PROJECT_DIR / "data" / "processed"
RAW_DIR = PROJECT_DIR / "data" / "raw"
RESULTS_DIR = PROJECT_DIR / "results"
MANUSCRIPT_DIR = PROJECT_DIR / "manuscript"

RESULTS_DIR.mkdir(exist_ok=True)
MANUSCRIPT_DIR.mkdir(exist_ok=True)

BASE_FILE = PROCESSED_DIR / "air_pollution_life_expectancy_2019.csv"
GDP_FILE = PROCESSED_DIR / "air_pollution_life_expectancy_gdp_2019.csv"
ADDITIONAL_FILE = RAW_DIR / "additional_variables_2019.csv"


# =========================================================
# 2. LOAD DATA
# =========================================================

print("=" * 65)
print("INDEPENDENT DATA QUALITY AUDIT")
print("=" * 65)

for path in [BASE_FILE, GDP_FILE, ADDITIONAL_FILE]:
    if not path.exists():
        raise FileNotFoundError(f"Required file not found: {path}")

base = pd.read_csv(BASE_FILE)
gdp_data = pd.read_csv(GDP_FILE)
additional = pd.read_csv(ADDITIONAL_FILE)

print("\nSOURCE DATASET SIZES")
print(f"Main dataset: {base.shape}")
print(f"GDP dataset: {gdp_data.shape}")
print(f"Additional variables: {additional.shape}")


# =========================================================
# 3. CHECK REQUIRED COLUMNS
# =========================================================

required_base = [
    "country_code", "country", "pm25", "life_expectancy"
]

required_gdp = required_base + ["gdp_per_capita"]

required_additional = [
    "country_code",
    "health_expenditure_pct_gdp",
    "secondary_enrolment",
    "urban_population_pct"
]

for column in required_base:
    if column not in base.columns:
        raise ValueError(f"Missing main dataset column: {column}")

for column in required_gdp:
    if column not in gdp_data.columns:
        raise ValueError(f"Missing GDP dataset column: {column}")

for column in required_additional:
    if column not in additional.columns:
        raise ValueError(f"Missing additional dataset column: {column}")


# =========================================================
# 4. CHECK COUNTRY CODES AND DUPLICATES
# =========================================================

def inspect_country_codes(df, dataset_name):

    codes = df["country_code"]

    missing_codes = int(codes.isna().sum())
    duplicate_codes = int(codes.duplicated().sum())

    print(f"\n{dataset_name}")
    print(f"Rows: {len(df)}")
    print(f"Unique country codes: {codes.nunique()}")
    print(f"Missing country codes: {missing_codes}")
    print(f"Duplicate country codes: {duplicate_codes}")

    if missing_codes > 0 or duplicate_codes > 0:
        raise ValueError(
            f"Country-code integrity problem in {dataset_name}"
        )


inspect_country_codes(base, "MAIN DATASET")
inspect_country_codes(gdp_data, "GDP DATASET")
inspect_country_codes(additional, "ADDITIONAL VARIABLES DATASET")


# =========================================================
# 5. VERIFY THAT GDP DATA MATCHES THE MAIN DATASET
# =========================================================

comparison = base[
    ["country_code", "country", "pm25", "life_expectancy"]
].merge(
    gdp_data[
        ["country_code", "country", "pm25", "life_expectancy"]
    ],
    on="country_code",
    how="outer",
    suffixes=("_base", "_gdp"),
    indicator=True,
    validate="one_to_one"
)

print("\nMAIN DATASET VS GDP DATASET")

print("Merge status:")
print(comparison["_merge"].value_counts().to_string())

for column in ["country", "pm25", "life_expectancy"]:

    left = comparison[f"{column}_base"]
    right = comparison[f"{column}_gdp"]

    if column == "country":
        matches = (
            left.fillna("").astype(str)
            == right.fillna("").astype(str)
        )
    else:
        matches = np.isclose(
            pd.to_numeric(left, errors="coerce"),
            pd.to_numeric(right, errors="coerce"),
            equal_nan=True
        )

    if not matches.all():
        raise ValueError(
            f"Mismatch detected in {column} between datasets"
        )

print("Core variables match between the two datasets.")


# =========================================================
# 6. BUILD THE COMBINED RESEARCH DATASET
# =========================================================

research = gdp_data.merge(
    additional,
    on="country_code",
    how="left",
    validate="one_to_one",
    indicator=True
)

print("\nADDITIONAL VARIABLES MERGE")
print(research["_merge"].value_counts().to_string())

unmatched_codes = research.loc[
    research["_merge"] == "left_only", "country_code"
].tolist()

print(f"Research records without additional-variable matches: "
      f"{len(unmatched_codes)}")

research = research.drop(columns=["_merge"])


# =========================================================
# 7. CONVERT ANALYSIS VARIABLES TO NUMERIC
# =========================================================

variables = [
    "pm25",
    "life_expectancy",
    "gdp_per_capita",
    "health_expenditure_pct_gdp",
    "secondary_enrolment",
    "urban_population_pct"
]

for variable in variables:

    research[variable] = pd.to_numeric(
        research[variable],
        errors="coerce"
    )


# =========================================================
# 8. CALCULATE MISSING-DATA COVERAGE
# =========================================================

coverage_records = []

for variable in variables:

    available = int(research[variable].notna().sum())
    missing = int(research[variable].isna().sum())

    coverage_records.append({
        "Variable": variable,
        "Available": available,
        "Missing": missing,
        "Total": len(research),
        "Coverage_percent": round(
            available / len(research) * 100, 2
        )
    })

coverage = pd.DataFrame(coverage_records)

print("\nMISSING-DATA COVERAGE")
print(coverage.to_string(index=False))


# =========================================================
# 9. CHECK NUMERICAL RANGES
# =========================================================

# These are screening rules, not automatic deletion rules.
range_rules = {
    "pm25": (0, None),
    "life_expectancy": (0, 120),
    "gdp_per_capita": (0, None),
    "health_expenditure_pct_gdp": (0, None),
    "secondary_enrolment": (0, None),
    "urban_population_pct": (0, 100)
}

range_records = []

for variable, (lower, upper) in range_rules.items():

    values = research[variable].dropna()

    below_lower = (
        int((values < lower).sum())
        if lower is not None else 0
    )

    above_upper = (
        int((values > upper).sum())
        if upper is not None else 0
    )

    range_records.append({
        "Variable": variable,
        "Minimum": values.min() if len(values) else np.nan,
        "Maximum": values.max() if len(values) else np.nan,
        "Below_lower_bound": below_lower,
        "Above_upper_bound": above_upper,
        "Screening_flags": below_lower + above_upper
    })

range_report = pd.DataFrame(range_records)

print("\nNUMERICAL RANGE SCREENING")
print(range_report.to_string(index=False))


# =========================================================
# 10. IDENTIFY COMPLETE-CASE SAMPLES
# =========================================================

# Original core sample
core_variables = [
    "pm25",
    "life_expectancy"
]

# GDP-adjusted sample
gdp_model_variables = [
    "pm25",
    "life_expectancy",
    "gdp_per_capita"
]

# Extended model variables
extended_model_variables = [
    "pm25",
    "life_expectancy",
    "gdp_per_capita",
    "health_expenditure_pct_gdp",
    "urban_population_pct"
]

# Secondary enrolment is not included in the extended model
# because of its lower data coverage.

core_n = int(
    research[core_variables].notna().all(axis=1).sum()
)

gdp_n = int(
    research[gdp_model_variables].notna().all(axis=1).sum()
)

extended_n = int(
    research[extended_model_variables].notna().all(axis=1).sum()
)

print("\nCOMPLETE-CASE SAMPLE SIZES")
print(f"Core sample: {core_n}")
print(f"GDP model sample: {gdp_n}")
print(f"Extended model sample: {extended_n}")

print(
    "\nSecondary enrolment available:",
    int(research["secondary_enrolment"].notna().sum())
)


# =========================================================
# 11. SAVE AUDIT OUTPUTS
# =========================================================

coverage_path = RESULTS_DIR / "independent_coverage_audit.csv"
range_path = RESULTS_DIR / "independent_range_audit.csv"
combined_path = RESULTS_DIR / "independent_research_dataset.csv"

coverage.to_csv(coverage_path, index=False)
range_report.to_csv(range_path, index=False)
research.to_csv(combined_path, index=False)


# =========================================================
# 12. CREATE HUMAN-READABLE AUDIT REPORT
# =========================================================

report_path = (
    MANUSCRIPT_DIR / "independent_data_quality_audit.md"
)

with open(report_path, "w", encoding="utf-8") as file:

    file.write("# Independent Data Quality Audit\n\n")
    file.write(
        f"Audit date: {datetime.now().isoformat(timespec='seconds')}\n\n"
    )

    file.write("## Dataset structure\n\n")
    file.write(f"- Main sample: {len(base)} records\n")
    file.write(f"- GDP dataset: {len(gdp_data)} records\n")
    file.write(f"- Additional-variable source: {len(additional)} records\n")
    file.write(
        f"- Combined research sample: {len(research)} records\n\n"
    )

    file.write("## Missing-data coverage\n\n")
    file.write(coverage.to_markdown(index=False))
    file.write("\n\n")

    file.write("## Numerical range screening\n\n")
    file.write(range_report.to_markdown(index=False))
    file.write("\n\n")

    file.write("## Complete-case samples\n\n")
    file.write(f"- Core sample: {core_n}\n")
    file.write(f"- GDP model sample: {gdp_n}\n")
    file.write(f"- Extended model sample: {extended_n}\n\n")

    file.write("## Methodological notes\n\n")
    file.write(
        "Additional variables were merged onto the 200-record "
        "research dataset using country_code. Records in the "
        "additional-variable source that were not part of the "
        "research sample were not added as new observations.\n\n"
    )

    file.write(
        "Numerical range checks are screening procedures. "
        "Flagged values are not automatically removed and require "
        "source verification and substantive assessment.\n\n"
    )

    file.write(
        "Coverage figures were calculated directly from the merged "
        "dataset. Complete-case samples were calculated using "
        "non-missing values in the specified model variables.\n"
    )


# =========================================================
# 13. FINAL SUMMARY
# =========================================================

print("\n" + "=" * 65)
print("INDEPENDENT AUDIT COMPLETED")
print("=" * 65)

print(f"Coverage report: {coverage_path}")
print(f"Range report: {range_path}")
print(f"Combined dataset: {combined_path}")
print(f"Markdown report: {report_path}")

print("\nNo observations were automatically deleted.")
print("Review all range flags before interpreting the results.")
