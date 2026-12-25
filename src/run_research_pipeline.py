
from pathlib import Path
import subprocess
import sys
from datetime import datetime

# =========================================================
# 1. PROJECT CONFIGURATION
# =========================================================

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"

RESULTS = ROOT / "results"
FIGURES = ROOT / "figures"
MANUSCRIPT = ROOT / "manuscript"

for folder in [RESULTS, FIGURES, MANUSCRIPT]:
    folder.mkdir(parents=True, exist_ok=True)

PYTHON = sys.executable

# =========================================================
# 2. REQUIRED INPUT FILES
# =========================================================

required_inputs = [
    ROOT / "data/raw/pm25_worldbank.csv",
    ROOT / "data/raw/life_expectancy_worldbank.csv",
    ROOT / "data/raw/API_EN.ATM.PM25.MC.M3_DS2_en_csv_v2_12701/Metadata_Country_API_EN.ATM.PM25.MC.M3_DS2_en_csv_v2_12701.csv",
    ROOT / "data/raw/gdp_per_capita_worldbank_2019.csv",
    ROOT / "data/raw/additional_variables_2019.csv",
    ROOT / "data/raw/API_EN.ATM.PM25.MC.M3_DS2_en_csv_v2_12701/Metadata_Indicator_API_EN.ATM.PM25.MC.M3_DS2_en_csv_v2_12701.csv",
    ROOT / "data/raw/API_SP.DYN.LE00.IN_DS2_en_csv_v2_372/Metadata_Indicator_API_SP.DYN.LE00.IN_DS2_en_csv_v2_372.csv",
    ROOT / "data/raw/metadata_gdp_per_capita.csv",
    ROOT / "data/raw/metadata_health_expenditure.csv",
    ROOT / "data/raw/metadata_secondary_enrolment.csv",
    ROOT / "data/raw/metadata_urban_population.csv",
]

print("=" * 70)
print("2019 AIR POLLUTION AND LIFE EXPECTANCY RESEARCH PIPELINE")
print("=" * 70)

print("Project directory:", ROOT)
print("Python executable:", PYTHON)
print("Started:", datetime.now().isoformat(timespec="seconds"))

for file in required_inputs:
    if not file.exists():
        raise FileNotFoundError(
            f"Required input file is missing: {file}"
        )

print("\nAll required input files are present.")

# =========================================================
# 3. DEFINE ANALYSIS WORKFLOW
# =========================================================


steps = [
    ("Inventory retained raw sources", "source_file_inventory.py"),
    ("Prepare core 2019 dataset", "prepare_dataset.py"),
    ("Merge retained GDP data", "merge_gdp.py"),
    ("Run core data-quality audit", "data_quality_audit.py"),
    (
        "Independent data quality audit",
        "independent_data_quality_audit.py",
    ),
    (
        "Audit indicator metadata and coverage",
        "indicator_metadata_audit_v2.py",
    ),
    (
        "Verify pipeline dataset consistency",
        "verify_pipeline_consistency.py",
    ),
    ("Create core descriptive analyses", "analyse_data.py"),
    ("Run percentile-correlation sensitivity", "sensitivity_analysis.py"),
    (
        "Independent regression replication",
        "independent_model_replication.py",
    ),
    (
        "Correlation and VIF diagnostics",
        "extended_model_diagnostics.py",
    ),
    (
        "Model validation and influence diagnostics",
        "final_model_validation.py",
    ),
    (
        "Influence sensitivity analysis",
        "extended_influence_sensitivity.py",
    ),
    ("Create detailed research tables", "create_research_tables.py"),
    ("Create research figure", "create_figure1.py"),
    (
        "Create publication regression table",
        "create_publication_regression_table.py",
    ),
]


# =========================================================
# 4. EXECUTE EACH STEP
# =========================================================

for number, (description, script_name) in enumerate(steps, start=1):

    script_path = SRC / script_name

    print("\n" + "=" * 70)
    print(f"STEP {number}/{len(steps)}: {description}")
    print("=" * 70)

    if not script_path.exists():
        raise FileNotFoundError(
            f"Analysis script not found: {script_path}"
        )

    subprocess.run(
        [PYTHON, str(script_path)],
        cwd=ROOT,
        check=True,
    )

    print(f"\nSTEP {number} COMPLETED: {description}")

# =========================================================
# 5. VERIFY EXPECTED OUTPUTS
# =========================================================

expected_outputs = [
    RESULTS / "source_file_inventory.txt",
    RESULTS / "data_quality_audit.txt",
    RESULTS / "independent_research_dataset.csv",
    RESULTS / "independent_coverage_audit.csv",
    RESULTS / "independent_range_audit.csv",
    RESULTS / "indicator_metadata_audit.csv",
    RESULTS / "indicator_metadata_audit_v2.csv",
    RESULTS / "independent_model_replication.csv",
    RESULTS / "extended_model_vif.csv",
    RESULTS / "predictor_correlations.csv",
    RESULTS / "extended_model_excluded.csv",
    RESULTS / "extended_model_influence.csv",
    RESULTS / "extended_model_test_diagnostics.csv",
    RESULTS / "extended_influence_sensitivity.csv",
    RESULTS / "descriptive_statistics.csv",
    RESULTS / "correlation_results.csv",
    RESULTS / "sensitivity_analysis_results.csv",
    RESULTS / "table1_descriptive_statistics.csv",
    RESULTS / "table2_correlations.csv",
    RESULTS / "table3_model_summary.csv",
    RESULTS / "table3_regression_results.csv",
    RESULTS / "table3_publication_regression.csv",
    RESULTS / "table4_influence_sensitivity.csv",
    FIGURES / "pm25_distribution.png",
    FIGURES / "life_expectancy_distribution.png",
    FIGURES / "pm25_life_expectancy_scatter.png",
    FIGURES / "extended_model_residual_diagnostics.png",
    FIGURES / "figure1_pm25_life_expectancy.png",
    FIGURES / "figure1_pm25_life_expectancy.pdf",
    MANUSCRIPT / "independent_data_quality_audit.md",
    MANUSCRIPT / "indicator_metadata_audit.md",
    MANUSCRIPT / "indicator_metadata_audit_v2.md",
    MANUSCRIPT / "table3_publication_regression.md",
]

print("\n" + "=" * 70)
print("FINAL OUTPUT VERIFICATION")
print("=" * 70)

missing_outputs = []

for file in expected_outputs:
    if file.exists() and file.stat().st_size > 0:
        print("[OK]     ", file.relative_to(ROOT))
    else:
        print("[MISSING]", file.relative_to(ROOT))
        missing_outputs.append(file)

# =========================================================
# 6. FINAL STATUS
# =========================================================

print("\n" + "=" * 70)

if missing_outputs:
    print("PIPELINE FINISHED WITH MISSING OUTPUTS")
    print("Missing files:", len(missing_outputs))
    raise RuntimeError(
        "Some expected research outputs were not generated."
    )

print("ALL PIPELINE STEPS COMPLETED SUCCESSFULLY")
print("All expected output files exist and are non-empty.")
print("Finished:", datetime.now().isoformat(timespec="seconds"))
print("=" * 70)
