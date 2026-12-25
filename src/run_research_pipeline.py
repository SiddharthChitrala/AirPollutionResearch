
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
    ROOT / "data/processed/air_pollution_life_expectancy_2019.csv",
    ROOT / "data/processed/air_pollution_life_expectancy_gdp_2019.csv",
    ROOT / "data/raw/additional_variables_2019.csv",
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
    (
        "Independent data quality audit",
        "independent_data_quality_audit.py",
    ),
    (
        "Verify pipeline dataset consistency",
        "verify_pipeline_consistency.py",
    ),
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
    (
        "Create research figure",
        "create_figure1.py",
    ),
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
    RESULTS / "independent_research_dataset.csv",
    RESULTS / "independent_coverage_audit.csv",
    RESULTS / "independent_range_audit.csv",
    RESULTS / "independent_model_replication.csv",
    RESULTS / "extended_model_vif.csv",
    RESULTS / "predictor_correlations.csv",
    RESULTS / "extended_model_influence.csv",
    RESULTS / "extended_influence_sensitivity.csv",
    RESULTS / "table3_publication_regression.csv",
    FIGURES / "extended_model_residual_diagnostics.png",
    FIGURES / "figure1_pm25_life_expectancy.png",
    FIGURES / "figure1_pm25_life_expectancy.pdf",
    MANUSCRIPT / "independent_data_quality_audit.md",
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
