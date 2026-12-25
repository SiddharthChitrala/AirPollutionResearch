
"""
Check the minimum PM2.5 value in three prepared research datasets.

Run from the AirPollutionResearch project root:
    python src/check_pm25_minimum.py
"""

from pathlib import Path
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATASETS = [
    "data/processed/air_pollution_life_expectancy_2019.csv",
    "data/processed/air_pollution_life_expectancy_gdp_2019.csv",
    "results/independent_research_dataset.csv",
]


def check_dataset(relative_path: str) -> None:
    file_path = PROJECT_ROOT / relative_path

    print("\n" + "=" * 72)
    print(f"FILE: {relative_path}")
    print("=" * 72)

    if not file_path.exists():
        print("FILE NOT FOUND")
        return

    try:
        df = pd.read_csv(file_path)
    except Exception as exc:
        print(f"Could not read file: {exc}")
        return

    if "pm25" not in df.columns:
        print("ERROR: No 'pm25' column found.")
        return

    values = pd.to_numeric(
        df["pm25"], errors="coerce"
    ).dropna()

    if values.empty:
        print("No valid PM2.5 values found.")
        return

    minimum_index = values.idxmin()

    print(f"Rows: {len(df)}")
    print(f"Valid PM2.5 values: {len(values)}")
    print(f"Minimum PM2.5: {values.loc[minimum_index]:.9f}")

    columns_to_show = [
        column
        for column in ["country_code", "country", "pm25"]
        if column in df.columns
    ]

    print("Record with minimum PM2.5:")
    print(
        df.loc[minimum_index, columns_to_show].to_string()
    )


def main() -> None:
    print("2019 PM2.5 MINIMUM-VALUE CHECK")
    print(f"Project directory: {PROJECT_ROOT}")

    for dataset in DATASETS:
        check_dataset(dataset)

    print("\nCheck completed.")


if __name__ == "__main__":
    main()
