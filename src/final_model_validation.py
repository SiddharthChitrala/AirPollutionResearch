
import pandas as pd
import numpy as np
import statsmodels.api as sm
import matplotlib.pyplot as plt

from statsmodels.stats.diagnostic import (
    het_breuschpagan,
    linear_reset
)
from statsmodels.stats.stattools import durbin_watson, jarque_bera

# -----------------------------------------
# 1. Load and merge data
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

# -----------------------------------------
# 2. Fit extended model
# -----------------------------------------

predictors = [
    "pm25",
    "log_gdp",
    "health_expenditure_pct_gdp",
    "urban_population_pct"
]

X = sm.add_constant(analysis[predictors])
y = analysis["life_expectancy"]

# Ordinary OLS fit for diagnostic tests
ols_model = sm.OLS(y, X).fit()

# HC3 robust inference
robust_model = ols_model.get_robustcov_results(cov_type="HC3")
joint_adjustment_test = robust_model.wald_test(
    "health_expenditure_pct_gdp = 0, urban_population_pct = 0",
    scalar=True,
)

quadratic_X = X.copy()
quadratic_X["pm25_squared"] = analysis["pm25"] ** 2
quadratic_model = sm.OLS(y, quadratic_X).fit(cov_type="HC3")

print("========== MODEL SUMMARY ==========")
print("Observations:", int(ols_model.nobs))
print("R-squared:", round(ols_model.rsquared, 4))
print(
    "HC3 joint Wald test for health expenditure and urban population:",
    "statistic=", round(float(joint_adjustment_test.statistic), 4),
    "p-value=", float(joint_adjustment_test.pvalue),
)

# -----------------------------------------
# 3. Breusch-Pagan test
# -----------------------------------------

bp = het_breuschpagan(
    ols_model.resid,
    ols_model.model.exog
)

print("\n========== BREUSCH-PAGAN TEST ==========")
print("LM statistic:", round(bp[0], 4))
print("LM p-value:", round(bp[1], 4))
print("F statistic:", round(bp[2], 4))
print("F p-value:", round(bp[3], 4))

# -----------------------------------------
# 4. Ramsey RESET test
# -----------------------------------------

reset = linear_reset(
    ols_model,
    power=2,
    use_f=True
)
jb_statistic, jb_p_value, residual_skewness, residual_kurtosis = (
    jarque_bera(ols_model.resid)
)

print("\n========== RAMSEY RESET TEST ==========")
print("F statistic:", round(float(reset.statistic), 4))
print("P-value:", round(float(reset.pvalue), 4))

# -----------------------------------------
# 5. Durbin-Watson statistic
# -----------------------------------------

dw = durbin_watson(ols_model.resid)

print("\n========== DURBIN-WATSON ==========")
print("Statistic:", round(dw, 4))
print("Note: Cross-sectional data have no natural time order.")

print("\n========== JARQUE-BERA RESIDUAL NORMALITY TEST ==========")
print("Statistic:", round(float(jb_statistic), 4))
print("P-value:", float(jb_p_value))
print("Residual skewness:", round(float(residual_skewness), 4))
print("Residual kurtosis:", round(float(residual_kurtosis), 4))

quadratic_ci = quadratic_model.conf_int().loc["pm25_squared"]
print("\n========== QUADRATIC PM2.5 SENSITIVITY ==========")
print("PM2.5-squared coefficient:", quadratic_model.params["pm25_squared"])
print("HC3 standard error:", quadratic_model.bse["pm25_squared"])
print("P-value:", quadratic_model.pvalues["pm25_squared"])
print("95% confidence interval:", quadratic_ci.tolist())

# -----------------------------------------
# 6. Influence diagnostics
# -----------------------------------------

influence = ols_model.get_influence()

diagnostics = analysis[
    ["country_code", "country"]
].copy()

diagnostics["standardized_residual"] = (
    influence.resid_studentized_internal
)
diagnostics["externally_studentized_residual"] = (
    influence.resid_studentized_external
)

diagnostics["leverage"] = influence.hat_matrix_diag
diagnostics["cooks_distance"] = influence.cooks_distance[0]

n = len(analysis)
k = X.shape[1]

cooks_threshold = 4 / n
leverage_threshold = 2 * k / n

print("\n========== INFLUENCE THRESHOLDS ==========")
print("Cook's distance threshold:", round(cooks_threshold, 4))
print("Leverage threshold:", round(leverage_threshold, 4))

print("\n========== LARGEST COOK'S DISTANCES ==========")

print(
    diagnostics.sort_values(
        "cooks_distance",
        ascending=False
    ).head(10).round(4).to_string(index=False)
)

flagged = diagnostics[
    diagnostics["cooks_distance"] > cooks_threshold
]
high_leverage = diagnostics[
    diagnostics["leverage"] > leverage_threshold
]

print("High-leverage observations:", len(high_leverage))
print("Cook's-distance flagged observations:", len(flagged))

print("\nObservations above Cook's distance threshold:")
print(flagged[["country_code", "country", "cooks_distance"]].to_string(index=False))

# -----------------------------------------
# 7. Save diagnostic results
# -----------------------------------------

diagnostics.to_csv(
    "results/extended_model_influence.csv",
    index=False
)

test_results = pd.DataFrame([
    {
        "Diagnostic": "Breusch-Pagan LM",
        "Statistic": bp[0],
        "P_value": bp[1],
        "Observations": n,
    },
    {
        "Diagnostic": "Breusch-Pagan F",
        "Statistic": bp[2],
        "P_value": bp[3],
        "Observations": n,
    },
    {
        "Diagnostic": "Ramsey RESET F (power=2)",
        "Statistic": float(reset.statistic),
        "P_value": float(reset.pvalue),
        "Observations": n,
    },
    {
        "Diagnostic": "Jarque-Bera residual normality",
        "Statistic": float(jb_statistic),
        "P_value": float(jb_p_value),
        "Observations": n,
    },
    {
        "Diagnostic": "Joint HC3 Wald test: health expenditure and urban population",
        "Statistic": float(joint_adjustment_test.statistic),
        "P_value": float(joint_adjustment_test.pvalue),
        "Observations": n,
    },
    {
        "Diagnostic": "Quadratic PM2.5 term (HC3 t test; sensitivity)",
        "Statistic": quadratic_model.tvalues["pm25_squared"],
        "P_value": quadratic_model.pvalues["pm25_squared"],
        "Observations": n,
    },
    {
        "Diagnostic": "Durbin-Watson (order-dependent; not interpreted)",
        "Statistic": dw,
        "P_value": np.nan,
        "Observations": n,
    },
])
test_results.to_csv(
    "results/extended_model_test_diagnostics.csv",
    index=False,
)

# -----------------------------------------
# 8. Residual plots
# -----------------------------------------

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# Residuals versus fitted values
axes[0].scatter(
    ols_model.fittedvalues,
    ols_model.resid,
    alpha=0.7
)

car = analysis.loc[analysis["country_code"] == "CAF"]
if not car.empty:
    car_index = car.index[0]
    car_position = analysis.index.get_loc(car_index)
    axes[0].annotate(
        "Central African Republic",
        (
            ols_model.fittedvalues.iloc[car_position],
            ols_model.resid.iloc[car_position],
        ),
        xytext=(8, 8),
        textcoords="offset points",
        fontsize=9,
    )

axes[0].axhline(0, linestyle="--")
axes[0].set_xlabel("Fitted life expectancy")
axes[0].set_ylabel("Residual")
axes[0].set_title("Residuals versus fitted values (N=189)")

# Residual histogram
axes[1].hist(
    ols_model.resid,
    bins=20,
    edgecolor="black"
)

axes[1].set_xlabel("Residual")
axes[1].set_ylabel("Frequency")
axes[1].set_title("Distribution of residuals")

plt.tight_layout()

plt.savefig(
    "figures/extended_model_residual_diagnostics.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# Cook's distance plot
diagnostic_codes = diagnostics[["country_code", "country"]].copy()
diagnostic_codes["cooks_distance"] = influence.cooks_distance[0]

fig, ax = plt.subplots(figsize=(10, 6))
ax.scatter(
    range(1, len(diagnostic_codes) + 1),
    diagnostic_codes["cooks_distance"],
    alpha=0.7,
)
ax.axhline(
    cooks_threshold,
    linestyle="--",
    color="black",
    linewidth=1,
    label=f"Cook threshold = {cooks_threshold:.4f}",
)
ax.set_xlabel("Observation")
ax.set_ylabel("Cook's distance")
ax.set_title("Cook's Distance for the Extended Model (N=189)")

for _, row in diagnostic_codes[
    diagnostic_codes["cooks_distance"] > cooks_threshold
].iterrows():
    position = diagnostic_codes.index.get_loc(row.name) + 1
    ax.annotate(
        "Central African Republic" if row["country_code"] == "CAF" else row["country_code"],
        (position, row["cooks_distance"]),
        xytext=(4, 4),
        textcoords="offset points",
        fontsize=8,
    )

ax.legend()
plt.tight_layout()
plt.savefig(
    "figures/cooks_distance.png",
    dpi=300,
    bbox_inches="tight",
)
plt.close()

print("\nSaved:")
print("results/extended_model_influence.csv")
print("results/extended_model_test_diagnostics.csv")
print("figures/extended_model_residual_diagnostics.png")
