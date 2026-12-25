import pandas as pd
from pathlib import Path
from scipy.stats import pearsonr, spearmanr

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "air_pollution_life_expectancy_2019.csv"
)

RESULTS_DIR = PROJECT_DIR / "results"
RESULTS_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA_PATH)

# 1. Correlations using the full dataset
def calculate_correlations(data, label):
    pearson_r, pearson_p = pearsonr(
        data["pm25"], data["life_expectancy"]
    )

    spearman_r, spearman_p = spearmanr(
        data["pm25"], data["life_expectancy"]
    )

    print(f"\n========== {label} ==========")
    print("Observations:", len(data))
    print("Pearson correlation:", pearson_r)
    print("Pearson p-value:", pearson_p)
    print("Spearman correlation:", spearman_r)
    print("Spearman p-value:", spearman_p)

    return {
        "dataset": label,
        "observations": len(data),
        "pearson_r": pearson_r,
        "pearson_p": pearson_p,
        "spearman_r": spearman_r,
        "spearman_p": spearman_p
    }


original_results = calculate_correlations(
    df, "ORIGINAL DATASET"
)

# 2. Calculate the 1st and 99th percentiles
pm25_lower = df["pm25"].quantile(0.01)
pm25_upper = df["pm25"].quantile(0.99)

life_lower = df["life_expectancy"].quantile(0.01)
life_upper = df["life_expectancy"].quantile(0.99)

# 3. Keep observations within all four percentile limits
filtered_df = df[
    (df["pm25"] >= pm25_lower)
    & (df["pm25"] <= pm25_upper)
    & (df["life_expectancy"] >= life_lower)
    & (df["life_expectancy"] <= life_upper)
].copy()

# 4. Show which observations were excluded
excluded_df = df.loc[~df.index.isin(filtered_df.index)]

print("\n========== PERCENTILE LIMITS ==========")
print("PM2.5 lower limit:", pm25_lower)
print("PM2.5 upper limit:", pm25_upper)
print("Life expectancy lower limit:", life_lower)
print("Life expectancy upper limit:", life_upper)

print("\n========== EXCLUDED OBSERVATIONS ==========")
print("Number excluded:", len(excluded_df))

if len(excluded_df) > 0:
    print(
        excluded_df[
            ["country", "pm25", "life_expectancy"]
        ].to_string(index=False)
    )

# 5. Recalculate correlations
filtered_results = calculate_correlations(
    filtered_df, "SENSITIVITY DATASET (1ST–99TH PERCENTILES)"
)

# 6. Save comparison
comparison = pd.DataFrame([
    original_results,
    filtered_results
])

comparison.to_csv(
    RESULTS_DIR / "sensitivity_analysis_results.csv",
    index=False
)

print("\n========== ANALYSIS COMPLETED ==========")
print("Saved comparison to:", RESULTS_DIR)