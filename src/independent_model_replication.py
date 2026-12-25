
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm


# --------------------------------------------------
# 1. Load independently audited research dataset
# --------------------------------------------------

ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = ROOT / "results" / "independent_research_dataset.csv"
OUTPUT_FILE = ROOT / "results" / "independent_model_replication.csv"

df = pd.read_csv(INPUT_FILE)

# Variables required by the extended model
required = [
    "pm25",
    "life_expectancy",
    "gdp_per_capita",
    "health_expenditure_pct_gdp",
    "urban_population_pct",
]

# Use one common complete-case sample for all models
analysis = df.dropna(subset=required).copy()

if (analysis["gdp_per_capita"] <= 0).any():
    raise ValueError("GDP per capita must be positive before log transformation.")

analysis["log_gdp"] = np.log(analysis["gdp_per_capita"])

print("=" * 65)
print("INDEPENDENT REGRESSION REPLICATION")
print("=" * 65)

print("Original observations:", len(df))
print("Complete-case observations:", len(analysis))


# --------------------------------------------------
# 2. Define three regression models
# --------------------------------------------------

models = {
    "Model 1: PM2.5 only": [
        "pm25",
    ],
    "Model 2: PM2.5 + log GDP": [
        "pm25",
        "log_gdp",
    ],
    "Model 3: Extended model": [
        "pm25",
        "log_gdp",
        "health_expenditure_pct_gdp",
        "urban_population_pct",
    ],
}

results = []

# --------------------------------------------------
# 3. Fit models using HC3 robust standard errors
# --------------------------------------------------

for model_name, predictors in models.items():

    X = analysis[predictors]
    X = sm.add_constant(X)

    y = analysis["life_expectancy"]

    fitted = sm.OLS(y, X).fit(cov_type="HC3")

    print("\n" + "-" * 65)
    print(model_name)
    print("-" * 65)

    print("Observations:", int(fitted.nobs))
    print("R-squared:", round(fitted.rsquared, 4))
    print("Adjusted R-squared:", round(fitted.rsquared_adj, 4))
    print("AIC:", round(fitted.aic, 4))

    confidence_intervals = fitted.conf_int()

    for variable in fitted.params.index:

        row = {
            "Model": model_name,
            "Variable": variable,
            "Coefficient": fitted.params[variable],
            "HC3_Standard_Error": fitted.bse[variable],
            "P_value": fitted.pvalues[variable],
            "CI_lower": confidence_intervals.loc[variable, 0],
            "CI_upper": confidence_intervals.loc[variable, 1],
            "Observations": int(fitted.nobs),
            "R_squared": fitted.rsquared,
            "Adjusted_R_squared": fitted.rsquared_adj,
            "AIC": fitted.aic,
        }

        results.append(row)

        print(
            f"{variable:30s}"
            f"Coefficient: {fitted.params[variable]:9.4f}  "
            f"SE: {fitted.bse[variable]:8.4f}  "
            f"p: {fitted.pvalues[variable]:.4f}"
        )


# --------------------------------------------------
# 4. Save independent replication results
# --------------------------------------------------

output = pd.DataFrame(results)
output.to_csv(OUTPUT_FILE, index=False)

print("\n" + "=" * 65)
print("REPLICATION COMPLETED")
print("=" * 65)

print("Results saved to:", OUTPUT_FILE)
print("\nPM2.5 coefficients:")
print(
    output.loc[
        output["Variable"] == "pm25",
        [
            "Model",
            "Coefficient",
            "HC3_Standard_Error",
            "P_value",
            "CI_lower",
            "CI_upper",
            "Observations",
        ],
    ].to_string(index=False)
)
