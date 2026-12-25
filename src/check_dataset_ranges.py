"""
Independently inspect coverage and minimum/maximum values in the audited
2019 research dataset.

Run from the AirPollutionResearch project root:
    python src/check_dataset_ranges.py

This script reads the existing independent research dataset and does not
modify any files.
"""

from pathlib import Path
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_ROOT / "results" / "independent_research_dataset.csv"

VARIABLES = [
    "pm25",
    "life_expectancy",
    "gdp_per_capita",
    "health_expenditure_pct_gdp",
    "secondary_enrolment",
    "urban_population_pct",
]


def main() -> None:
    print("2019 RESEARCH DATASET: COVERAGE AND RANGE CHECK")
    print(f"Project directory: {PROJECT_ROOT}")
    print(f"Dataset: {DATA_FILE}")

    if not DATA_FILE.exists():
        print("\nERROR: Dataset file was not found.")
        return

    df = pd.read_csv(DATA_FILE)
    print(f"\nTotal research records: {len(df)}")

    if "country_code" in df.columns:
        print(f"Unique country codes: {df['country_code'].nunique()}")
        print(f"Missing country codes: {df['country_code'].isna().sum()}")
        print(f"Duplicate country codes: {df['country_code'].duplicated().sum()}")

    print("\nMISSING-DATA COVERAGE")
    print("-" * 88)
    print(f"{'Variable':35} {'Available':>10} {'Missing':>10} {'Total':>10}")
    print("-" * 88)

    for variable in VARIABLES:
        if variable not in df.columns:
            print(f"{variable:35} COLUMN NOT FOUND")
            continue

        values = pd.to_numeric(df[variable], errors="coerce")
        available = int(values.notna().sum())
        missing = int(values.isna().sum())
        print(f"{variable:35} {available:10d} {missing:10d} {len(df):10d}")

    print("\nMINIMUM AND MAXIMUM VALUES")
    print("-" * 100)

    for variable in VARIABLES:
        if variable not in df.columns:
            continue

        values = pd.to_numeric(df[variable], errors="coerce")
        valid = values.dropna()

        print(f"\nVariable: {variable}")

        if valid.empty:
            print("No valid numeric values.")
            continue

        min_index = valid.idxmin()
        max_index = valid.idxmax()

        print(f"Minimum: {valid.loc[min_index]:.9f}")
        print(
            "Minimum record:",
            df.loc[min_index, ["country_code", "country"]].to_dict()
            if {"country_code", "country"}.issubset(df.columns)
            else min_index,
        )

        print(f"Maximum: {valid.loc[max_index]:.9f}")
        print(
            "Maximum record:",
            df.loc[max_index, ["country_code", "country"]].to_dict()
            if {"country_code", "country"}.issubset(df.columns)
            else max_index,
        )

    print("\nRange and coverage check completed. No source files were modified.")


if __name__ == "__main__":
    main()
