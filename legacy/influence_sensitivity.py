
import pandas as pd
import numpy as np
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

RESULTS_DIR = PROJECT_DIR / "results"
RESULTS_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA_PATH)

# Prepare the complete-case dataset
df["log_gdp"] = np.log(df["gdp_per_capita"])

df = df.dropna(
    subset=["pm25", "life_expectancy", "log_gdp"]
).copy()


def fit_model(data, label):
    X = sm.add_constant(data[["pm25", "log_gdp"]])
    y = data["life_expectancy"]

    model = sm.OLS(y, X).fit(cov_type="HC3")

    confidence = model.conf_int().loc["pm25"]

    result = {
        "analysis": label,
        "observations": len(data),
        "pm25_coefficient": model.params["pm25"],
        "pm25_p_value": model.pvalues["pm25"],
        "pm25_ci_lower": confidence.iloc[0],
        "pm25_ci_upper": confidence.iloc[1],
        "log_gdp_coefficient": model.params["log_gdp"],
        "log_gdp_p_value": model.pvalues["log_gdp"],
        "r_squared": model.rsquared
    }

    return result


# Fit original model and calculate Cook's distance
X = sm.add_constant(df[["pm25", "log_gdp"]])
y = df["life_expectancy"]

original_model = sm.OLS(y, X).fit()
influence = OLSInfluence(original_model)

df["cooks_distance"] = influence.cooks_distance[0]

threshold = 4 / len(df)

# Identify observations flagged by Cook's distance
flagged_countries = df.loc[
    df["cooks_distance"] > threshold,
    "country"
].tolist()

print("Cook's distance threshold:", threshold)
print("Flagged observations:", flagged_countries)

# Run the different sensitivity models
results = []

results.append(
    fit_model(df, "All observations")
)

results.append(
    fit_model(
        df[df["country"] != "Central African Republic"],
        "Exclude Central African Republic"
    )
)

results.append(
    fit_model(
        df[df["country"] != "Nigeria"],
        "Exclude Nigeria"
    )
)

results.append(
    fit_model(
        df[~df["country"].isin(flagged_countries)],
        "Exclude all Cook's distance flagged observations"
    )
)

comparison = pd.DataFrame(results)

print("\n========== INFLUENCE SENSITIVITY RESULTS ==========")
print(comparison.to_string(index=False))

output_path = RESULTS_DIR / "influence_sensitivity_results.csv"

comparison.to_csv(output_path, index=False)

print("\nSaved results to:", output_path)
print("\nINFLUENCE SENSITIVITY ANALYSIS COMPLETED.")
