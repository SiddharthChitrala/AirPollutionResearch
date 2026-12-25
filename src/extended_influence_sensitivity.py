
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

required = [
    "life_expectancy",
    "pm25",
    "log_gdp",
    "health_expenditure_pct_gdp",
    "urban_population_pct"
]

analysis = df.dropna(subset=required).copy()

predictors = [
    "pm25",
    "log_gdp",
    "health_expenditure_pct_gdp",
    "urban_population_pct"
]

# -----------------------------------------
# 2. Identify influential observations
# -----------------------------------------

X = sm.add_constant(analysis[predictors])
y = analysis["life_expectancy"]

initial_model = sm.OLS(y, X).fit()

influence = initial_model.get_influence()
analysis["cooks_distance"] = influence.cooks_distance[0]

threshold = 4 / len(analysis)

flagged_codes = analysis.loc[
    analysis["cooks_distance"] > threshold,
    "country_code"
].tolist()

print("Initial observations:", len(analysis))
print("Cook's distance threshold:", round(threshold, 5))
print("Flagged countries:", flagged_codes)

# -----------------------------------------
# 3. Define sensitivity samples
# -----------------------------------------

samples = {
    "All observations": analysis,
    "Exclude Central African Republic": analysis[
        analysis["country_code"] != "CAF"
    ],
    "Exclude Lesotho": analysis[
        analysis["country_code"] != "LSO"
    ],
    "Exclude Nigeria": analysis[
        analysis["country_code"] != "NGA"
    ],
    "Exclude all Cook's flagged": analysis[
        ~analysis["country_code"].isin(flagged_codes)
    ]
}

# -----------------------------------------
# 4. Fit and compare models
# -----------------------------------------

results = []

for name, sample in samples.items():

    X_sample = sm.add_constant(sample[predictors])
    y_sample = sample["life_expectancy"]

    model = sm.OLS(y_sample, X_sample).fit(cov_type="HC3")

    ci = model.conf_int().loc["pm25"]

    results.append({
        "Analysis": name,
        "Observations": int(model.nobs),
        "PM25_coefficient": model.params["pm25"],
        "PM25_robust_SE": model.bse["pm25"],
        "PM25_p_value": model.pvalues["pm25"],
        "PM25_CI_lower": ci.iloc[0],
        "PM25_CI_upper": ci.iloc[1],
        "R_squared": model.rsquared
    })

comparison = pd.DataFrame(results)

print("\n========== INFLUENCE SENSITIVITY RESULTS ==========")
print(comparison.round(4).to_string(index=False))

comparison.to_csv(
    "results/extended_influence_sensitivity.csv",
    index=False
)

print("\nSaved: results/extended_influence_sensitivity.csv")
