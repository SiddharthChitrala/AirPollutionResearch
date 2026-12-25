
import pandas as pd
import numpy as np
import statsmodels.api as sm
from statsmodels.stats.outliers_influence import variance_inflation_factor

# Load data
df = pd.read_csv(
    "data/processed/air_pollution_life_expectancy_gdp_2019.csv"
)

additional = pd.read_csv(
    "data/raw/additional_variables_2019.csv"
)

# Merge additional variables
df = df.merge(
    additional[
        [
            "country_code",
            "health_expenditure_pct_gdp",
            "urban_population_pct"
        ]
    ],
    on="country_code",
    how="left",
    validate="one_to_one"
)

df["log_gdp"] = np.log(df["gdp_per_capita"])

variables = [
    "life_expectancy",
    "pm25",
    "log_gdp",
    "health_expenditure_pct_gdp",
    "urban_population_pct"
]

# Check missing values
print("\n========== MISSING VALUES ==========")
print(df[variables].isna().sum())

# Identify excluded observations
complete = df.dropna(subset=variables)
excluded = df.loc[~df.index.isin(complete.index)]

print("\n========== EXCLUDED OBSERVATIONS ==========")
print(
    excluded[
        ["country_code", "country"]
    ].to_string(index=False)
)

print("\nComplete observations:", len(complete))
print("Excluded observations:", len(excluded))

# Correlation matrix
predictors = [
    "pm25",
    "log_gdp",
    "health_expenditure_pct_gdp",
    "urban_population_pct"
]

print("\n========== PREDICTOR CORRELATIONS ==========")
correlations = complete[predictors].corr()
print(correlations.round(3))

# Variance Inflation Factors
X = sm.add_constant(complete[predictors])

vif_results = []

for i, column in enumerate(X.columns):
    if column == "const":
        continue

    vif = variance_inflation_factor(X.values, i)

    vif_results.append({
        "Variable": column,
        "VIF": vif
    })

vif_df = pd.DataFrame(vif_results)

print("\n========== VIF RESULTS ==========")
print(vif_df.round(3).to_string(index=False))

# Save results
correlations.to_csv("results/predictor_correlations.csv")
vif_df.to_csv("results/extended_model_vif.csv", index=False)

excluded[
    ["country_code", "country"]
].to_csv("results/extended_model_excluded.csv", index=False)

print("\nDiagnostics saved in results folder.")
