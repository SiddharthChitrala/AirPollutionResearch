
import requests
import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_DIR / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

INDICATORS = {
    "health_expenditure_pct_gdp": "SH.XPD.CHEX.GD.ZS",
    "secondary_enrolment": "SE.SEC.ENRR",
    "urban_population_pct": "SP.URB.TOTL.IN.ZS"
}

YEAR = "2019"

all_data = None

for variable_name, indicator_code in INDICATORS.items():

    print(f"\nDownloading {variable_name} ({indicator_code})...")

    url = (
        f"https://api.worldbank.org/v2/country/all/"
        f"indicator/{indicator_code}"
    )

    params = {
        "date": YEAR,
        "format": "json",
        "per_page": 20000
    }

    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()

    result = response.json()

    if not isinstance(result, list) or len(result) < 2:
        raise ValueError(
            f"Unexpected API response for {indicator_code}"
        )

    records = []

    for item in result[1] or []:

        country_code = item.get("countryiso3code")
        value = item.get("value")

        if country_code and value is not None:
            records.append({
                "country_code": country_code,
                variable_name: value
            })

    variable_df = pd.DataFrame(records)

    if variable_df.empty:
        raise ValueError(
            f"No usable data returned for {indicator_code}"
        )

    if variable_df["country_code"].duplicated().any():
        raise ValueError(
            f"Duplicate country codes for {indicator_code}"
        )

    if all_data is None:
        all_data = variable_df
    else:
        all_data = all_data.merge(
            variable_df,
            on="country_code",
            how="outer",
            validate="one_to_one"
        )

    print("Records downloaded:", len(variable_df))


output_path = RAW_DIR / "additional_variables_2019.csv"

all_data.to_csv(output_path, index=False)

print("\n========== DOWNLOAD COMPLETED ==========")
print("Total country codes:", len(all_data))
print("Saved:", output_path)

# Check coverage against our actual research sample
main_path = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "air_pollution_life_expectancy_2019.csv"
)

main_df = pd.read_csv(main_path)

coverage = main_df[
    ["country_code", "country"]
].merge(
    all_data,
    on="country_code",
    how="left",
    validate="one_to_one"
)

variables = list(INDICATORS.keys())

print("\n========== COVERAGE IN RESEARCH SAMPLE ==========")

for variable in variables:

    available = coverage[variable].notna().sum()
    missing = coverage[variable].isna().sum()

    print(f"\n{variable}")
    print("Available:", available)
    print("Missing:", missing)
    print("Coverage (%):", round(available / len(coverage) * 100, 2))

print("\n========== INDIA AND UK ==========")

print(
    coverage[
        coverage["country_code"].isin(["IND", "GBR"])
    ].to_string(index=False)
)
