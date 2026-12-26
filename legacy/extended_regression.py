
import pandas as pd
import numpy as np
import statsmodels.api as sm

# -----------------------------------------
# 1. Load datasets
# -----------------------------------------

gdp_file = "data/processed/air_pollution_life_expectancy_gdp_2019.csv"
additional_file = "data/raw/additional_variables_2019.csv"

df = pd.read_csv(gdp_file)
additional = pd.read_csv(additional_file)

print("GDP dataset shape:", df.shape)
print("Additional variables shape:", additional.shape)

# -----------------------------------------
# 2. Merge additional variables
# -----------------------------------------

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

# -----------------------------------------
# 3. Prepare analysis variables
# -----------------------------------------

df["log_gdp"] = np.log(df["gdp_per_capita"])

required = [
    "life_expectancy",
    "pm25",
    "log_gdp",
    "health_expenditure_pct_gdp",
    "urban_population_pct"
]

analysis = df.dropna(subset=required).copy()

print("\n========== SAMPLE SUMMARY ==========")
print("Original GDP dataset:", len(df))
print("Complete observations:", len(analysis))
print("Excluded observations:", len(df) - len(analysis))

# -----------------------------------------
# 4. Model A: PM2.5 + GDP
# -----------------------------------------

y = analysis["life_expectancy"]

X_a = analysis[["pm25", "log_gdp"]]
X_a = sm.add_constant(X_a)

model_a = sm.OLS(y, X_a).fit(cov_type="HC3")

# -----------------------------------------
# 5. Model B: Add health and urbanisation
# -----------------------------------------

X_b = analysis[
    [
        "pm25",
        "log_gdp",
        "health_expenditure_pct_gdp",
        "urban_population_pct"
    ]
]

X_b = sm.add_constant(X_b)

model_b = sm.OLS(y, X_b).fit(cov_type="HC3")

# -----------------------------------------
# 6. Display results
# -----------------------------------------

def show_results(model, title):
    print(f"\n========== {title} ==========")
    print("Observations:", int(model.nobs))
    print("R-squared:", round(model.rsquared, 4))
    print("Adjusted R-squared:", round(model.rsquared_adj, 4))

    results = pd.DataFrame({
        "Coefficient": model.params,
        "Robust_SE": model.bse,
        "P_value": model.pvalues,
        "CI_lower": model.conf_int()[0],
        "CI_upper": model.conf_int()[1]
    })

    print("\n", results.round(4))


show_results(model_a, "MODEL A: PM2.5 + GDP")
show_results(model_b, "MODEL B: PM2.5 + GDP + HEALTH + URBAN")

# -----------------------------------------
# 7. Save results
# -----------------------------------------

comparison = pd.DataFrame({
    "Model": ["Model A", "Model B"],
    "Observations": [int(model_a.nobs), int(model_b.nobs)],
    "R_squared": [model_a.rsquared, model_b.rsquared],
    "Adjusted_R_squared": [
        model_a.rsquared_adj,
        model_b.rsquared_adj
    ],
    "PM25_coefficient": [
        model_a.params["pm25"],
        model_b.params["pm25"]
    ],
    "PM25_p_value": [
        model_a.pvalues["pm25"],
        model_b.pvalues["pm25"]
    ]
})

comparison.to_csv(
    "results/extended_model_comparison.csv",
    index=False
)

print("\nSaved: results/extended_model_comparison.csv")
