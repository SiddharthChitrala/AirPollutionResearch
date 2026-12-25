
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent

INPUT = ROOT / "results" / "independent_model_replication.csv"
CSV_OUTPUT = ROOT / "results" / "table3_publication_regression.csv"
MD_OUTPUT = ROOT / "manuscript" / "table3_publication_regression.md"

df = pd.read_csv(INPUT)

models = [
    "Model 1: PM2.5 only",
    "Model 2: PM2.5 + log GDP",
    "Model 3: Extended model",
]

variables = [
    ("pm25", "PM2.5 exposure"),
    ("log_gdp", "Log GDP per capita"),
    ("health_expenditure_pct_gdp", "Health expenditure (% GDP)"),
    ("urban_population_pct", "Urban population (%)"),
]

def significance(p):
    if p < 0.001:
        return "***"
    elif p < 0.01:
        return "**"
    elif p < 0.05:
        return "*"
    return ""

rows = []

for variable, label in variables:
    row = {"Variable": label}

    for model in models:
        match = df[
            (df["Model"] == model) &
            (df["Variable"] == variable)
        ]

        if match.empty:
            row[model] = "—"
            continue

        result = match.iloc[0]

        coefficient = (
            f"{result['Coefficient']:.4f}"
            f"{significance(result['P_value'])}"
        )

        standard_error = f"({result['HC3_Standard_Error']:.4f})"
        confidence_interval = (
            f"[{result['CI_lower']:.4f}, {result['CI_upper']:.4f}]"
        )

        row[model] = (
            f"{coefficient} {standard_error} {confidence_interval}"
        )

    rows.append(row)

# Model-level statistics
statistics = [
    ("Observations", "Observations", 0),
    ("R_squared", "R-squared", 4),
    ("Adjusted_R_squared", "Adjusted R-squared", 4),
    ("AIC", "AIC", 2),
]

for column, label, decimals in statistics:
    row = {"Variable": label}

    for model in models:
        selected = df[df["Model"] == model]

        if selected.empty:
            row[model] = "—"
            continue

        value = selected.iloc[0][column]

        if decimals == 0:
            row[model] = str(int(value))
        else:
            row[model] = f"{value:.{decimals}f}"

    rows.append(row)

table = pd.DataFrame(rows)

# Save CSV
table.to_csv(CSV_OUTPUT, index=False)

# Save manuscript Markdown table
markdown = table.to_markdown(index=False)

report = f"""# Table 3. Regression analysis

**Outcome:** Life expectancy at birth (years)

**Study year:** 2019

**Sample:** 189 World Bank economy observations.

**Estimator:** Ordinary least squares (OLS).

**Standard errors:** HC3 heteroscedasticity-robust standard errors.

{markdown}

**Notes:** Coefficients are reported with HC3 robust standard errors
in parentheses and 95% confidence intervals in brackets. The PM2.5
coefficient is the conditional difference in life expectancy (years)
per 1 µg/m³ difference in PM2.5; log GDP is the natural logarithm of
GDP per capita in current US dollars. Estimates are observational
associations, not causal effects.

* p < 0.05; ** p < 0.01; *** p < 0.001.

A dash indicates that the variable was not included in that model.
"""

MD_OUTPUT.write_text(report, encoding="utf-8")

print("=" * 65)
print("PUBLICATION REGRESSION TABLE CREATED")
print("=" * 65)

print(table.to_string(index=False))

print("\nFiles saved:")
print(CSV_OUTPUT)
print(MD_OUTPUT)
