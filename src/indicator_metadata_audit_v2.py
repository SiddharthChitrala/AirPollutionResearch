
import pandas as pd
from pathlib import Path
from datetime import date

# =====================================================
# 1. PROJECT PATHS
# =====================================================

PROJECT_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_DIR / "data" / "raw"
RESULTS_DIR = PROJECT_DIR / "results"
MANUSCRIPT_DIR = PROJECT_DIR / "manuscript"

RESULTS_DIR.mkdir(parents=True, exist_ok=True)
MANUSCRIPT_DIR.mkdir(parents=True, exist_ok=True)


# =====================================================
# 2. METADATA FILE LOCATIONS
# =====================================================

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


# =====================================================
# 3. EXPECTED INDICATOR CODES
# =====================================================

expected_codes = {
    "PM2.5 exposure": "EN.ATM.PM25.MC.M3",
    "Life expectancy": "SP.DYN.LE00.IN",
    "GDP per capita": "NY.GDP.PCAP.CD",
    "Health expenditure": "SH.XPD.CHEX.GD.ZS",
    "Secondary enrolment": "SE.SEC.ENRR",
    "Urban population": "SP.URB.TOTL.IN.ZS",
}


# =====================================================
# 4. PREVIOUSLY AUDITED DATA COVERAGE
# =====================================================

coverage = {
    "PM2.5 exposure": 200,
    "Life expectancy": 200,
    "GDP per capita": 196,
    "Health expenditure": 192,
    "Secondary enrolment": 138,
    "Urban population": 200,
}

ORIGINAL_SAMPLE_SIZE = 200


# =====================================================
# 5. METADATA EXTRACTION FUNCTION
# =====================================================

def get_field(row, possible_names):

    for column in possible_names:

        if column in row.index:

            value = row[column]

            if pd.notna(value):
                return value

    return None


# =====================================================
# 6. READ AND VERIFY METADATA
# =====================================================

records = []

for variable, file_path in metadata_files.items():

    print(f"\nChecking: {variable}")

    if not file_path.exists():
        raise FileNotFoundError(
            f"Metadata file not found: {file_path}"
        )

    metadata_df = pd.read_csv(file_path)

    if metadata_df.empty:
        raise ValueError(
            f"Metadata file is empty: {file_path}"
        )

    row = metadata_df.iloc[0]

    indicator_code = get_field(
        row, ["id", "INDICATOR_CODE"]
    )

    indicator_name = get_field(
        row, ["name", "INDICATOR_NAME"]
    )

    source = get_field(
        row, ["source", "SOURCE"]
    )

    source_organisation = get_field(
        row, ["sourceOrganization", "SOURCE_ORGANIZATION"]
    )

    definition = get_field(
        row, ["sourceNote", "SOURCE_NOTE"]
    )

    # Extract readable source name from API metadata
    if isinstance(source, dict):
        source = source.get("value")

    # Validate required fields
    if indicator_code != expected_codes[variable]:
        raise ValueError(
            f"Incorrect indicator code for {variable}: "
            f"{indicator_code}"
        )

    if not indicator_name:
        raise ValueError(
            f"Missing indicator name: {variable}"
        )

    if not source_organisation:
        raise ValueError(
            f"Missing source organisation: {variable}"
        )

    if not definition:
        raise ValueError(
            f"Missing definition: {variable}"
        )

    records.append({
        "Variable": variable,
        "Indicator code": indicator_code,
        "Indicator name": indicator_name,
        "World Bank source": source,
        "Source organisation": source_organisation,
        "Definition": definition,
        "Available observations": coverage[variable],
        "Missing observations":
            ORIGINAL_SAMPLE_SIZE - coverage[variable],
        "Original sample size": ORIGINAL_SAMPLE_SIZE,
        "Metadata file": str(
            file_path.relative_to(PROJECT_DIR)
        ),
    })

    print(f"  Indicator code: {indicator_code}")
    print(f"  Indicator name: {indicator_name}")
    print("  Metadata verification: PASSED")


# =====================================================
# 7. CREATE CONSOLIDATED DATAFRAME
# =====================================================

audit = pd.DataFrame(records)


# =====================================================
# 8. SAVE CSV REPORT
# =====================================================

csv_path = RESULTS_DIR / "indicator_metadata_audit_v2.csv"

audit.to_csv(
    csv_path,
    index=False,
    encoding="utf-8-sig"
)


# =====================================================
# 9. CREATE MARKDOWN REPORT
# =====================================================

report_path = (
    MANUSCRIPT_DIR / "indicator_metadata_audit_v2.md"
)

with open(report_path, "w", encoding="utf-8") as file:

    file.write("# Indicator Metadata Audit\n\n")

    file.write(
        f"Audit date: {date.today()}\n\n"
    )

    file.write(
        f"Original sample size: {ORIGINAL_SAMPLE_SIZE}\n\n"
    )

    file.write("## Indicator inventory\n\n")

    for record in records:

        file.write(
            f"### {record['Variable']}\n\n"
        )

        file.write(
            f"- Indicator code: `{record['Indicator code']}`\n"
        )

        file.write(
            f"- Indicator name: {record['Indicator name']}\n"
        )

        file.write(
            f"- World Bank source: {record['World Bank source']}\n"
        )

        file.write(
            f"- Source organisation: "
            f"{record['Source organisation']}\n"
        )

        file.write(
            f"- Available observations: "
            f"{record['Available observations']}\n"
        )

        file.write(
            f"- Missing observations: "
            f"{record['Missing observations']}\n"
        )

        file.write(
            f"- Metadata file: `{record['Metadata file']}`\n\n"
        )

        file.write(
            f"**Definition:** {record['Definition']}\n\n"
        )

    file.write("## Data coverage summary\n\n")

    file.write(
        "| Variable | Available | Missing | Total |\n"
    )

    file.write("|---|---:|---:|---:|\n")

    for record in records:

        file.write(
            f"| {record['Variable']} "
            f"| {record['Available observations']} "
            f"| {record['Missing observations']} "
            f"| {ORIGINAL_SAMPLE_SIZE} |\n"
        )

    file.write("\n## Methodological notes\n\n")

    file.write(
        "All six indicators are distributed through the "
        "World Bank World Development Indicators database. "
        "Their underlying source organisations differ.\n\n"
    )

    file.write(
        "The metadata describe indicator definitions and "
        "reported sources. They do not independently establish "
        "the accuracy of individual country observations.\n\n"
    )

    file.write(
        "The coverage figures in this report are carried forward "
        "from the earlier data audit and must be independently "
        "recalculated against the research dataset.\n"
    )


# =====================================================
# 10. FINAL VERIFICATION
# =====================================================

print("\n" + "=" * 55)
print("INDICATOR METADATA AUDIT COMPLETED")
print("=" * 55)

print(f"Indicators verified: {len(audit)}")

print("\nVerified indicators:")

print(
    audit[
        ["Variable", "Indicator code", "Indicator name"]
    ].to_string(index=False)
)

print("\nFiles created:")
print(csv_path)
print(report_path)

print("\nAll six metadata files passed validation.")
