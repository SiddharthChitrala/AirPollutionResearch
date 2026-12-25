
import pandas as pd
from pathlib import Path
from datetime import date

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

# Coverage in the original 200-observation research sample
coverage = {
    "PM2.5 exposure": 200,
    "Life expectancy": 200,
    "GDP per capita": 196,
    "Health expenditure": 192,
    "Secondary enrolment": 138,
    "Urban population": 200,
}

records = []

for variable, file_path in metadata_files.items():

    if not file_path.exists():
        raise FileNotFoundError(f"Missing metadata file: {file_path}")

    metadata = pd.read_csv(file_path).iloc[0]

    records.append({
        "Variable": variable,
        "Indicator code": metadata.get("id"),
        "Indicator name": metadata.get("name"),
        "World Bank source": metadata.get("source", {}).get("value")
            if isinstance(metadata.get("source"), dict)
            else metadata.get("source"),
        "Source organisation": metadata.get("sourceOrganization"),
        "Definition": metadata.get("sourceNote"),
        "Available observations": coverage[variable],
        "Original sample size": 200,
        "Metadata file": str(file_path.relative_to(PROJECT_DIR)),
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
        file.write(f"- Source: {record['World Bank source']}\n")
        file.write(
            f"- Source organisation: {record['Source organisation']}\n"
        )
        file.write(
            f"- Available observations: "
            f"{record['Available observations']} / 200\n"
        )
        file.write(f"- Metadata file: `{record['Metadata file']}`\n\n")
        file.write(f"**Definition:** {record['Definition']}\n\n")

    file.write("## Data coverage summary\n\n")
    file.write("| Variable | Available | Missing |\n")
    file.write("|---|---:|---:|\n")

    for variable, available in coverage.items():
        missing = 200 - available
        file.write(f"| {variable} | {available} | {missing} |\n")

    file.write("\n## Complete-case analysis\n\n")
    file.write(
        "The extended regression analysis uses 189 observations "
        "with complete data for all variables included in that model. "
        "The original research sample contains 200 observations.\n\n"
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
