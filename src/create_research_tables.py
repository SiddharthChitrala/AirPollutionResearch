
import pandas as pd
import numpy as np
import statsmodels.api as sm

# -----------------------------------------
# 1. Load and prepare data
# -----------------------------------------

df = pd.read_csv(
    "data/processed/air_pollution_life_expectancy_gdp_2019.csv"
)

additional = pd.read_csv(
    "data/raw/additional_variables_2019.csv"
)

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
    "gdp_per_capita",
    "health_expenditure_pct_gdp",
    "urban_population_pct"
]

required = variables

analysis = df.dropna(subset=required).copy()

print("Research sample:", len(analysis))

# -----------------------------------------
# 2. Table 1: Descriptive statistics
# -----------------------------------------

labels = {
    "life_expectancy": "Life expectancy (years)",
    "pm25": "PM2.5 exposure (µg/m³)",
    "gdp_per_capita": "GDP per capita (US$)",
    "health_expenditure_pct_gdp": "Health expenditure (% GDP)",
    "urban_population_pct": "Urban population (%)"
}

descriptive = analysis[variables].describe().T

table1 = pd.DataFrame({
    "Variable": [labels[v] for v in descriptive.index],
    "N": descriptive["count"].astype(int),
    "Mean": descriptive["mean"],
    "SD": descriptive["std"],
    "Minimum": descriptive["min"],
    "Median": descriptive["50%"],
    "Maximum": descriptive["max"]
})

table1.to_csv("results/table1_descriptive_statistics.csv", index=False)

# -----------------------------------------
# 3. Table 2: Correlation matrix
# -----------------------------------------

correlation_data = analysis[
    [
        "life_expectancy",
        "pm25",
        "log_gdp",
        "health_expenditure_pct_gdp",
        "urban_population_pct"
    ]
]

correlations = correlation_data.corr(method="pearson")

correlations.to_csv("results/table2_correlations.csv")

# -----------------------------------------
# 4. Table 3: Regression models
# -----------------------------------------

y = analysis["life_expectancy"]

model_variables = [
    ["pm25"],
    ["pm25", "log_gdp"],
    [
        "pm25",
        "log_gdp",
        "health_expenditure_pct_gdp",
        "urban_population_pct"
    ]
]

models = []

for predictors in model_variables:
    X = sm.add_constant(analysis[predictors])
    model = sm.OLS(y, X).fit(cov_type="HC3")
    models.append(model)

rows = []

for variable in [
    "const",
    "pm25",
    "log_gdp",
    "health_expenditure_pct_gdp",
    "urban_population_pct"
]:

    row = {"Variable": variable}

    for index, model in enumerate(models, start=1):

        if variable in model.params.index:

            ci = model.conf_int().loc[variable]

            row[f"Model_{index}_Coefficient"] = model.params[variable]
            row[f"Model_{index}_Robust_SE"] = model.bse[variable]
            row[f"Model_{index}_P_value"] = model.pvalues[variable]
            row[f"Model_{index}_CI_lower"] = ci.iloc[0]
            row[f"Model_{index}_CI_upper"] = ci.iloc[1]

    rows.append(row)

table3 = pd.DataFrame(rows)

table3.to_csv("results/table3_regression_results.csv", index=False)

# Model summary
summary = pd.DataFrame({
    "Model": ["Model 1", "Model 2", "Model 3"],
    "Observations": [int(m.nobs) for m in models],
    "R_squared": [m.rsquared for m in models],
    "Adjusted_R_squared": [m.rsquared_adj for m in models],
    "AIC": [m.aic for m in models]
})

summary.to_csv("results/table3_model_summary.csv", index=False)

# -----------------------------------------
# 5. Table 4: Influence sensitivity
# -----------------------------------------

sensitivity = pd.read_csv(
    "results/extended_influence_sensitivity.csv"
)

sensitivity.to_csv(
    "results/table4_influence_sensitivity.csv",
    index=False
)

# -----------------------------------------
# 6. Print results
# -----------------------------------------

print("\n========== TABLE 1: DESCRIPTIVE STATISTICS ==========")
print(table1.round(3).to_string(index=False))

print("\n========== TABLE 2: PEARSON CORRELATIONS ==========")
print(correlations.round(3))

print("\n========== TABLE 3: REGRESSION RESULTS ==========")
print(table3.round(4).to_string(index=False))

print("\n========== MODEL SUMMARY ==========")
print(summary.round(4).to_string(index=False))

print("\n========== TABLE 4: SENSITIVITY ANALYSIS ==========")
print(sensitivity.round(4).to_string(index=False))

print("\nAll four research tables have been saved in results/.")
