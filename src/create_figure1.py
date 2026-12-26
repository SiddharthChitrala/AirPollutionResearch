
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# -----------------------------------------
# 1. Load and merge datasets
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

data = df.dropna(subset=required).copy()

# -----------------------------------------
# 2. Calculate descriptive association
# -----------------------------------------

correlation = data["pm25"].corr(data["life_expectancy"])

slope, intercept = np.polyfit(
    data["pm25"],
    data["life_expectancy"],
    1
)

x_line = np.linspace(
    data["pm25"].min(),
    data["pm25"].max(),
    200
)

y_line = slope * x_line + intercept

# -----------------------------------------
# 3. Create scatter plot
# -----------------------------------------

fig, ax = plt.subplots(figsize=(10, 7))

ax.scatter(
    data["pm25"],
    data["life_expectancy"],
    alpha=0.65,
    s=45,
    label="Countries/economies"
)

ax.plot(
    x_line,
    y_line,
    linewidth=2,
    label="Unadjusted linear trend"
)

# Highlight India, the United Kingdom, and Central African Republic
highlights = [
    ("IND", "India", (8, 8)),
    ("CAF", "Central African Republic", (8, 8)),
]
for code, label, offset in highlights:
    country = data[data["country_code"] == code]

    if not country.empty:
        x = country["pm25"].iloc[0]
        y = country["life_expectancy"].iloc[0]

        ax.scatter(x, y, s=100, marker="D", zorder=5)
        ax.annotate(
            label,
            (x, y),
            xytext=offset,
            textcoords="offset points",
            fontsize=10
        )

# Place the United Kingdom label at data position (28, 86) and arrow to its marker.
uk = data[data["country_code"] == "GBR"]
if not uk.empty:
    uk_x = uk["pm25"].iloc[0]
    uk_y = uk["life_expectancy"].iloc[0]
    ax.scatter(uk_x, uk_y, s=100, marker="D", zorder=5)
    ax.annotate(
        "United Kingdom",
        xy=(uk_x, uk_y),
        xytext=(28, 86),
        textcoords="data",
        arrowprops={
            "arrowstyle": "-",
            "color": "0.35",
            "linewidth": 0.8,
            "shrinkA": 2,
            "shrinkB": 2,
        },
        fontsize=10,
        zorder=6,
    )

# -----------------------------------------
# 4. Add labels and title
# -----------------------------------------

ax.set_title(
    "Ambient PM2.5 Exposure and Life Expectancy, 2019",
    fontsize=14
)

ax.set_xlabel(
    "Population-weighted PM2.5 exposure (µg/m³)",
    fontsize=11
)

ax.set_ylabel(
    "Life expectancy at birth (years)",
    fontsize=11
)

ax.text(
    0.98,
    0.97,
    f"N = {len(data)}\nPearson r = {correlation:.3f}",
    transform=ax.transAxes,
    ha="right",
    va="top",
    bbox={"facecolor": "white", "alpha": 0.8}
)

ax.legend()
ax.grid(alpha=0.2)

plt.tight_layout()

# -----------------------------------------
# 5. Save PNG and PDF
# -----------------------------------------

plt.savefig(
    "figures/figure1_pm25_life_expectancy.png",
    dpi=300,
    bbox_inches="tight"
)

plt.savefig(
    "figures/figure1_pm25_life_expectancy.pdf",
    bbox_inches="tight",
    metadata={"CreationDate": None, "ModDate": None},
)

plt.close()

print("Figure created successfully.")
print("Observations:", len(data))
print("Pearson correlation:", round(correlation, 4))
print("Slope:", round(slope, 4))
print("Saved PNG and PDF in figures folder.")
