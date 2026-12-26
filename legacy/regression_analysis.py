
import pandas as pd
import numpy as np
import statsmodels.api as sm
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "air_pollution_life_expectancy_gdp_2019.csv"
)

RESULTS_DIR = PROJECT_DIR / "results"
RESULTS_DIR.mkdir(exist_ok=True)

# Load the merged dataset
df = pd.read_csv(DATA_PATH)

# Use complete observations for both models
analysis_df = df.dropna(
    subset=["pm25", "life_expectancy", "gdp_per_capita"]
).copy()

# GDP must be positive to calculate its natural logarithm
analysis_df = analysis_df[
    analysis_df["gdp_per_capita"] > 0
].copy()

analysis_df["log_gdp"] = np.log(
    analysis_df["gdp_per_capita"]
)

print("\n========== REGRESSION DATA ==========")
print("Original observations:", len(df))
print("Complete observations used:", len(analysis_df))
print("Excluded observations:", len(df) - len(analysis_df))

# Model 1: PM2.5 only
X1 = analysis_df[["pm25"]]
X1 = sm.add_constant(X1)

model1 = sm.OLS(
    analysis_df["life_expectancy"], X1
).fit(cov_type="HC3")

# Model 2: PM2.5 + log GDP per capita
X2 = analysis_df[["pm25", "log_gdp"]]
X2 = sm.add_constant(X2)

model2 = sm.OLS(
    analysis_df["life_expectancy"], X2
).fit(cov_type="HC3")

# Display results
print("\n========== MODEL 1: PM2.5 ONLY ==========")
print(model1.summary())

print("\n========== MODEL 2: PM2.5 + LOG GDP ==========")
print(model2.summary())

# Compare the models
comparison = pd.DataFrame({
    "model": [
        "PM2.5 only",
        "PM2.5 + log GDP"
    ],
    "observations": [
        int(model1.nobs),
        int(model2.nobs)
    ],
    "r_squared": [
        model1.rsquared,
        model2.rsquared
    ],
    "adjusted_r_squared": [
        model1.rsquared_adj,
        model2.rsquared_adj
    ],
    "aic": [
        model1.aic,
        model2.aic
    ]
})

print("\n========== MODEL COMPARISON ==========")
print(comparison.to_string(index=False))

# Save model comparison
comparison.to_csv(
    RESULTS_DIR / "regression_model_comparison.csv",
    index=False
)

# Save coefficient estimates and robust standard errors
coefficients = []

for model_name, model in [
    ("PM2.5 only", model1),
    ("PM2.5 + log GDP", model2)
]:
    for variable in model.params.index:
        coefficients.append({
            "model": model_name,
            "variable": variable,
            "coefficient": model.params[variable],
            "robust_standard_error": model.bse[variable],
            "p_value": model.pvalues[variable],
            "ci_lower": model.conf_int().loc[variable, 0],
            "ci_upper": model.conf_int().loc[variable, 1]
        })

coefficient_df = pd.DataFrame(coefficients)

coefficient_df.to_csv(
    RESULTS_DIR / "regression_coefficients.csv",
    index=False
)

print("\n========== SAVED FILES ==========")
print("regression_model_comparison.csv")
print("regression_coefficients.csv")

print("\nREGRESSION ANALYSIS COMPLETED.")
