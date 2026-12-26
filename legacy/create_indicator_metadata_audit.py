
import ast
from pathlib import Path
from datetime import date

import pandas as pd

# Project folders
PROJECT_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_DIR / "data" / "raw"
RESULTS_DIR = PROJECT_DIR / "results"
MANUSCRIPT_DIR = PROJECT_DIR / "manuscript"

RESULTS_DIR.mkdir(exist_ok=True)
MANUSCRIPT_DIR.mkdir(exist_ok=True)

# All six indicator metadata files
metadata_files = {
    "PM2.5 exposure":
        RAW_DIR / "API_EN.ATM.PM25.MC.M3_DS2_en_csv_v2_12701"
        / "Metadata_Indicator_API_EN.ATM.PM25.MC.M3_DS2_en_csv_v2_12701.csv",

    "Life expectancy":
        RAW_DIR / "API_SP.DYN.LE00.IN_DS2_en_csv_v2_372"
        / "Metadata_Indicator_API_SP.DYN.LE00.IN_DS2_en_csv_v2_372.csv",

    "GDP per capita":
        RAW_DIR / "metadata_gdp_per_capita.csv",

    "Health expenditure":
        RAW_DIR / "metadata_health_expenditure.csv",

    "Secondary enrolment":
        RAW_DIR / "metadata_secondary_enrolment.csv",

    "Urban population":
        RAW_DIR / "metadata_urban_population.csv",
}

gdp_data = pd.read_csv(
    PROJECT_DIR / "data" / "processed"
    / "air_pollution_life_expectancy_gdp_2019.csv"
)
additional_data = pd.read_csv(RAW_DIR / "additional_variables_2019.csv")
research = gdp_data.merge(
    additional_data,
    on="country_code",
    how="left",
    validate="one_to_one",
)
coverage_columns = {
    "PM2.5 exposure": "pm25",
    "Life expectancy": "life_expectancy",
    "GDP per capita": "gdp_per_capita",
    "Health expenditure": "health_expenditure_pct_gdp",
    "Secondary enrolment": "secondary_enrolment",
    "Urban population": "urban_population_pct",
}
coverage = {
    variable: int(research[column].notna().sum())
    for variable, column in coverage_columns.items()
}
original_sample_size = len(research)
complete_case_columns = [
    "pm25",
    "life_expectancy",
    "gdp_per_capita",
    "health_expenditure_pct_gdp",
    "urban_population_pct",
]
complete_case_count = int(
    research[complete_case_columns].notna().all(axis=1).sum()
)

records = []

for variable, file_path in metadata_files.items():

    if not file_path.exists():
        raise FileNotFoundError(f"Missing metadata file: {file_path}")

    metadata = pd.read_csv(file_path).iloc[0]
    metadata = metadata.rename(index={
        "INDICATOR_CODE": "id",
        "INDICATOR_NAME": "name",
        "SOURCE_NOTE": "sourceNote",
        "SOURCE_ORGANIZATION": "sourceOrganization",
    })
    source = metadata.get("source")
    if isinstance(source, str):
        try:
            source = ast.literal_eval(source)
        except (SyntaxError, ValueError):
            pass
    if isinstance(source, dict):
        source = source.get("value")
    if not source:
        source = "World Development Indicators"

    records.append({
        "Variable": variable,
        "Indicator code": metadata.get("id"),
        "Indicator name": metadata.get("name"),
        "Unit": {
            "PM2.5 exposure": "µg/m³",
            "Life expectancy": "years",
            "GDP per capita": "current US$ per person",
            "Health expenditure": "% of GDP",
            "Secondary enrolment": "gross enrolment ratio (%)",
            "Urban population": "% of total population",
        }[variable],
        "World Bank source": source,
        "Source organisation": metadata.get("sourceOrganization"),
        "Definition": metadata.get("sourceNote"),
        "Available observations": coverage[variable],
        "Original sample size": original_sample_size,
        "Metadata file": file_path.relative_to(PROJECT_DIR).as_posix(),
    })

# Create consolidated table
audit = pd.DataFrame(records)

csv_path = RESULTS_DIR / "indicator_metadata_audit.csv"
audit.to_csv(csv_path, index=False)

# Create readable Markdown report
report_path = MANUSCRIPT_DIR / "indicator_metadata_audit.md"

with open(report_path, "w", encoding="utf-8") as file:

    file.write("# Indicator Metadata Audit\n\n")
    file.write(f"Audit prepared: {date.today()}\n\n")
    file.write("## Research indicator inventory\n\n")

    for record in records:
        file.write(f"### {record['Variable']}\n\n")
        file.write(f"- Indicator code: `{record['Indicator code']}`\n")
        file.write(f"- Indicator name: {record['Indicator name']}\n")
        file.write(f"- Unit: {record['Unit']}\n")
        file.write(f"- Source: {record['World Bank source']}\n")
        file.write(
            f"- Source organisation: {record['Source organisation']}\n"
        )
        file.write(
            f"- Available observations: "
            f"{record['Available observations']} / {original_sample_size}\n"
        )
        file.write(f"- Metadata file: `{record['Metadata file']}`\n\n")
        file.write(f"**Definition:** {record['Definition']}\n\n")

    file.write("## Data coverage summary\n\n")
    file.write("| Variable | Available | Missing |\n")
    file.write("|---|---:|---:|\n")

    for variable, available in coverage.items():
        missing = original_sample_size - available
        file.write(f"| {variable} | {available} | {missing} |\n")

    file.write("\n## Complete-case analysis\n\n")
    file.write(
        f"The extended regression analysis uses {complete_case_count} "
        f"observations with complete data for all variables included "
        f"in that model. The original research sample contains "
        f"{original_sample_size} observations.\n\n"
    )

    file.write("## Important metadata limitation\n\n")
    file.write(
        "Metadata documents indicator definitions and stated sources. "
        "It does not independently validate the accuracy of the "
        "underlying country-level observations or establish that "
        "all historical source series use the same methodology.\n"
    )

print("Metadata audit created successfully.")
print(f"CSV: {csv_path}")
print(f"Markdown: {report_path}")
print(f"Indicators documented: {len(records)}")
