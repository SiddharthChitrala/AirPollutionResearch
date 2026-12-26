
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import statsmodels.api as sm

from pathlib import Path
from statsmodels.stats.outliers_influence import OLSInfluence

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "air_pollution_life_expectancy_gdp_2019.csv"
)

FIGURES_DIR = PROJECT_DIR / "figures"
RESULTS_DIR = PROJECT_DIR / "results"

FIGURES_DIR.mkdir(exist_ok=True)
RESULTS_DIR.mkdir(exist_ok=True)

# 1. Load data
df = pd.read_csv(DATA_PATH)

# 2. Prepare regression variables
df["log_gdp"] = np.log(df["gdp_per_capita"])

df = df.dropna(
    subset=["pm25", "life_expectancy", "log_gdp"]
).copy()

X = df[["pm25", "log_gdp"]]
X = sm.add_constant(X)

y = df["life_expectancy"]

# 3. Fit regression model
model = sm.OLS(y, X).fit(cov_type="HC3")

print("\n========== REGRESSION MODEL ==========")
print(model.summary())

# 4. Calculate diagnostic statistics
influence = OLSInfluence(model)

df["predicted_life_expectancy"] = model.fittedvalues
df["residual"] = model.resid

df["standardized_residual"] = influence.resid_studentized_internal
df["leverage"] = influence.hat_matrix_diag
df["cooks_distance"] = influence.cooks_distance[0]

# 5. Identify potentially unusual observations
n = len(df)
k = X.shape[1]

df["large_residual"] = (
    df["standardized_residual"].abs() > 3
)

df["high_leverage"] = (
    df["leverage"] > (2 * k / n)
)

df["influential"] = (
    df["cooks_distance"] > (4 / n)
)

print("\n========== DIAGNOSTIC THRESHOLDS ==========")
print("Observations:", n)
print("Number of predictors including intercept:", k)
print("High leverage threshold:", 2 * k / n)
print("Cook's distance threshold:", 4 / n)

print("\n========== LARGE STANDARDIZED RESIDUALS ==========")
print(
    df.loc[
        df["large_residual"],
        ["country", "standardized_residual"]
    ].to_string(index=False)
)

print("\n========== HIGH LEVERAGE OBSERVATIONS ==========")
print(
    df.loc[
        df["high_leverage"],
        ["country", "leverage"]
    ].sort_values("leverage", ascending=False)
    .to_string(index=False)
)

print("\n========== POTENTIALLY INFLUENTIAL OBSERVATIONS ==========")
print(
    df.loc[
        df["influential"],
        ["country", "cooks_distance"]
    ].sort_values("cooks_distance", ascending=False)
    .to_string(index=False)
)

# 6. Residual versus fitted plot
plt.figure(figsize=(9, 6))
plt.scatter(
    df["predicted_life_expectancy"],
    df["residual"],
    alpha=0.65
)
plt.axhline(0, linestyle="--")
plt.xlabel("Predicted life expectancy (years)")
plt.ylabel("Residuals (years)")
plt.title("Residuals versus Fitted Values")
plt.tight_layout()
plt.savefig(
    FIGURES_DIR / "regression_residuals.png",
    dpi=300
)
plt.close()

# 7. Residual distribution
plt.figure(figsize=(9, 6))
plt.hist(df["residual"], bins=25, edgecolor="black")
plt.xlabel("Regression residuals (years)")
plt.ylabel("Number of economies")
plt.title("Distribution of Regression Residuals")
plt.tight_layout()
plt.savefig(
    FIGURES_DIR / "regression_residual_distribution.png",
    dpi=300
)
plt.close()

# 8. Cook's distance plot
plt.figure(figsize=(11, 6))
plt.stem(
    range(len(df)),
    df["cooks_distance"],
    markerfmt=",",
    basefmt=" "
)
plt.axhline(
    4 / n,
    linestyle="--",
    label="Reference threshold (4/n)"
)
plt.xlabel("Observation index")
plt.ylabel("Cook's distance")
plt.title("Influence Diagnostics")
plt.legend()
plt.tight_layout()
plt.savefig(
    FIGURES_DIR / "cooks_distance.png",
    dpi=300
)
plt.close()

# 9. Save diagnostics
diagnostic_columns = [
    "country_code",
    "country",
    "pm25",
    "life_expectancy",
    "gdp_per_capita",
    "standardized_residual",
    "leverage",
    "cooks_distance",
    "large_residual",
    "high_leverage",
    "influential"
]

df[diagnostic_columns].to_csv(
    RESULTS_DIR / "regression_diagnostics.csv",
    index=False
)

print("\n========== DIAGNOSTICS COMPLETED ==========")
print("Saved diagnostic results:", RESULTS_DIR)
print("Saved diagnostic figures:", FIGURES_DIR)
