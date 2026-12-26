
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from pathlib import Path
from scipy.stats import pearsonr, spearmanr

# =========================================
# 1. PROJECT PATHS
# =========================================

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "air_pollution_life_expectancy_2019.csv"
)

FIGURES_DIR = PROJECT_DIR / "figures"
RESULTS_DIR = PROJECT_DIR / "results"

FIGURES_DIR.mkdir(exist_ok=True)
RESULTS_DIR.mkdir(exist_ok=True)

# =========================================
# 2. LOAD DATA
# =========================================

df = pd.read_csv(DATA_PATH)

print("\n========== DATASET INFORMATION ==========")

print("Number of observations:", len(df))
print("\nData types:")
print(df.dtypes)

# =========================================
# 3. DESCRIPTIVE STATISTICS
# =========================================

print("\n========== DESCRIPTIVE STATISTICS ==========")

statistics = df[["pm25", "life_expectancy"]].describe()

print(statistics)

statistics.to_csv(
    RESULTS_DIR / "descriptive_statistics.csv"
)

# =========================================
# 4. PM2.5 DISTRIBUTION
# =========================================

plt.figure(figsize=(9, 5))

sns.histplot(
    data=df,
    x="pm25",
    bins=20,
    kde=True
)

plt.title("Distribution of PM2.5 Exposure Across Economies (2019)")
plt.text(0.98, 0.95, f"N = {len(df)}", transform=plt.gca().transAxes, ha="right", va="top")
plt.xlabel("PM2.5 exposure (micrograms per cubic metre)")
plt.ylabel("Number of economies")

plt.tight_layout()

plt.savefig(
    FIGURES_DIR / "pm25_distribution.png",
    dpi=300
)

plt.close()

# =========================================
# 5. LIFE EXPECTANCY DISTRIBUTION
# =========================================

plt.figure(figsize=(9, 5))

sns.histplot(
    data=df,
    x="life_expectancy",
    bins=20,
    kde=True
)

plt.title("Distribution of Life Expectancy Across Economies (2019)")
plt.text(0.98, 0.95, f"N = {len(df)}", transform=plt.gca().transAxes, ha="right", va="top")
plt.xlabel("Life expectancy at birth (years)")
plt.ylabel("Number of economies")

plt.tight_layout()

plt.savefig(
    FIGURES_DIR / "life_expectancy_distribution.png",
    dpi=300
)

plt.close()

# =========================================
# 6. RELATIONSHIP BETWEEN VARIABLES
# =========================================

plt.figure(figsize=(9, 6))

sns.regplot(
    data=df,
    x="pm25",
    y="life_expectancy",
    seed=2026,
    scatter_kws={"alpha": 0.65},
    line_kws={"color": "red"}
)

plt.title("PM2.5 Exposure and Life Expectancy Across Economies (2019)")
plt.text(0.98, 0.95, f"N = {len(df)}", transform=plt.gca().transAxes, ha="right", va="top")
plt.xlabel("PM2.5 exposure (micrograms per cubic metre)")
plt.ylabel("Life expectancy at birth (years)")

plt.tight_layout()

plt.savefig(
    FIGURES_DIR / "pm25_life_expectancy_scatter.png",
    dpi=300
)

plt.close()

# =========================================
# 7. PEARSON CORRELATION
# =========================================

pearson_r, pearson_p = pearsonr(
    df["pm25"],
    df["life_expectancy"]
)

# =========================================
# 8. SPEARMAN CORRELATION
# =========================================

spearman_rho, spearman_p = spearmanr(
    df["pm25"],
    df["life_expectancy"]
)

print("\n========== CORRELATION RESULTS ==========")

print("Pearson correlation:", pearson_r)
print("Pearson p-value:", pearson_p)

print("\nSpearman correlation:", spearman_rho)
print("Spearman p-value:", spearman_p)

# =========================================
# 9. SAVE CORRELATION RESULTS
# =========================================

correlation_results = pd.DataFrame({
    "method": ["Pearson", "Spearman"],
    "correlation": [pearson_r, spearman_rho],
    "p_value": [pearson_p, spearman_p],
    "sample_size": [len(df), len(df)]
})

correlation_results.to_csv(
    RESULTS_DIR / "correlation_results.csv",
    index=False
)

# =========================================
# 10. INDIA AND UK COMPARISON
# =========================================

print("\n========== INDIA AND UK ==========")

print(
    df[df["country_code"].isin(["IND", "GBR"])]
    .to_string(index=False)
)

print("\n========== ANALYSIS COMPLETED ==========")
print("Figures saved in:", FIGURES_DIR)
print("Results saved in:", RESULTS_DIR)
