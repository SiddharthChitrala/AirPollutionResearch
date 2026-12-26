from pathlib import Path
import json
import shutil

import nbformat as nbf


PROJECT = Path(__file__).resolve().parent.parent
DELIVERABLES = PROJECT / "deliverables"


def md(source):
    return nbf.v4.new_markdown_cell(source)


def code(source):
    return nbf.v4.new_code_cell(source)


def build_notebook():
    cells = []

    cells.append(md("""# Association Between Ambient PM2.5 Air Pollution and Life Expectancy Across Countries and Economies in 2019

**Monolithic reproducibility notebook**

This notebook reconstructs the data from retained project files, verifies saved datasets, recalculates the principal analyses and displays the core findings.

> This is a cross-sectional, observational, country/economy-level ecological analysis. Results are associations, not causal effects."""))

    cells.append(code("""from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import statsmodels.api as sm
from scipy.stats import pearsonr, spearmanr
from statsmodels.stats.outliers_influence import variance_inflation_factor
from statsmodels.stats.diagnostic import het_breuschpagan, linear_reset

root = Path.cwd()
if not (root / "data").exists():
    root = next(p for p in [Path.cwd(), *Path.cwd().parents] if (p / "data").exists())
raw = root / "data" / "raw"
print("Project root:", root)
"""))

    cells.append(md("## 1. Data reconstruction"))
    cells.append(code("""pm = pd.read_csv(raw / "pm25_worldbank.csv", skiprows=4)
le = pd.read_csv(raw / "life_expectancy_worldbank.csv", skiprows=4)
country_meta = pd.read_csv(
    raw / "API_EN.ATM.PM25.MC.M3_DS2_en_csv_v2_12701"
    / "Metadata_Country_API_EN.ATM.PM25.MC.M3_DS2_en_csv_v2_12701.csv"
)
valid_codes = set(country_meta.loc[country_meta["Region"].notna(), "Country Code"].dropna())

pm25 = pm.loc[
    pm["Country Code"].isin(valid_codes),
    ["Country Name", "Country Code", "2019"],
].rename(columns={"Country Name": "country", "Country Code": "country_code", "2019": "pm25"})
pm25 = pm25.dropna(subset=["pm25"])
life = le.loc[
    le["Country Code"].isin(valid_codes),
    ["Country Code", "2019"],
].rename(columns={"Country Code": "country_code", "2019": "life_expectancy"})
life = life.dropna(subset=["life_expectancy"])
research = pm25.merge(life, on="country_code", how="inner", validate="one_to_one")

gdp = pd.read_csv(raw / "gdp_per_capita_worldbank_2019.csv")
research = research.merge(
    gdp[["country_code", "gdp_per_capita"]],
    on="country_code",
    how="left",
    validate="one_to_one",
)
additional = pd.read_csv(raw / "additional_variables_2019.csv")
research = additional.merge(research, on="country_code", how="right", validate="one_to_one")
research = research.sort_values("country").reset_index(drop=True)

print(research.shape)
print("Unique codes:", research["country_code"].nunique())
print("Duplicates:", research["country_code"].duplicated().sum())
research.head()
"""))

    cells.append(md("## 2. Coverage and integrity"))
    cells.append(code("""variables = [
    "pm25",
    "life_expectancy",
    "gdp_per_capita",
    "health_expenditure_pct_gdp",
    "secondary_enrolment",
    "urban_population_pct",
]
coverage = pd.DataFrame({
    "Available": research[variables].notna().sum(),
    "Missing": research[variables].isna().sum(),
})
coverage["Total"] = len(research)
coverage
"""))

    cells.append(code("""range_rows = []
for variable in variables:
    values = research[variable].dropna()
    minimum_index = values.idxmin()
    maximum_index = values.idxmax()
    range_rows.append({
        "Variable": variable,
        "Minimum": values.loc[minimum_index],
        "Minimum economy": research.loc[minimum_index, "country"],
        "Maximum": values.loc[maximum_index],
        "Maximum economy": research.loc[maximum_index, "country"],
    })
pd.DataFrame(range_rows)
"""))

    cells.append(code("""research.loc[
    research["country_code"].isin(["IND", "GBR"]),
    [
        "country_code", "country", "pm25", "life_expectancy",
        "gdp_per_capita", "health_expenditure_pct_gdp",
        "urban_population_pct",
    ],
]
"""))

    cells.append(md("## 3. Compare reconstructed and saved datasets"))
    cells.append(code("""core_saved = pd.read_csv(root / "data" / "processed" / "air_pollution_life_expectancy_2019.csv")
gdp_saved = pd.read_csv(root / "data" / "processed" / "air_pollution_life_expectancy_gdp_2019.csv")
audited = pd.read_csv(root / "results" / "independent_research_dataset.csv")

def compare(left, right, columns):
    left = left.sort_values("country_code").reset_index(drop=True)
    right = right.sort_values("country_code").reset_index(drop=True)
    differences = []
    for column in columns:
        if column not in left or column not in right:
            differences.append((column, "missing column"))
            continue
        if column == "country":
            equal = (
                left[column].fillna("").astype(str)
                == right[column].fillna("").astype(str)
            ).all()
        else:
            equal = np.allclose(
                pd.to_numeric(left[column], errors="coerce"),
                pd.to_numeric(right[column], errors="coerce"),
                equal_nan=True,
                rtol=1e-12,
                atol=1e-12,
            )
        if not equal:
            differences.append((column, "values differ"))
    return differences

print("Core differences:", compare(research, core_saved, ["country_code", "country", "pm25", "life_expectancy"]))
print("GDP differences:", compare(research, gdp_saved, ["country_code", "country", "pm25", "life_expectancy", "gdp_per_capita"]))
print("Audited differences:", compare(research, audited, ["country_code", "country", "pm25", "life_expectancy", "gdp_per_capita", "health_expenditure_pct_gdp", "secondary_enrolment", "urban_population_pct"]))
"""))

    cells.append(md("## 4. Descriptive statistics and correlations"))
    cells.append(code("""research[variables].describe().T
"""))
    cells.append(code("""print("Full-sample Pearson:", pearsonr(research["pm25"], research["life_expectancy"]))
print("Full-sample Spearman:", spearmanr(research["pm25"], research["life_expectancy"]))
"""))

    cells.append(md("## 5. Three common-sample regressions"))
    cells.append(code("""required = [
    "pm25", "life_expectancy", "gdp_per_capita",
    "health_expenditure_pct_gdp", "urban_population_pct",
]
analysis = research.dropna(subset=required).copy()
analysis["log_gdp"] = np.log(analysis["gdp_per_capita"])
print("Complete cases:", len(analysis))
print("Excluded:", len(research) - len(analysis))
print("Positive GDP:", (analysis["gdp_per_capita"] > 0).all())

models = {
    "Model 1: PM2.5 only": ["pm25"],
    "Model 2: PM2.5 + log GDP": ["pm25", "log_gdp"],
    "Model 3: Extended": [
        "pm25", "log_gdp", "health_expenditure_pct_gdp",
        "urban_population_pct",
    ],
}
fits = {}
rows = []
for name, predictors in models.items():
    fitted = sm.OLS(
        analysis["life_expectancy"],
        sm.add_constant(analysis[predictors]),
    ).fit(cov_type="HC3")
    fits[name] = fitted
    confidence = fitted.conf_int()
    for variable in fitted.params.index:
        rows.append({
            "Model": name,
            "Variable": variable,
            "Coefficient": fitted.params[variable],
            "HC3 SE": fitted.bse[variable],
            "p": fitted.pvalues[variable],
            "CI low": confidence.loc[variable, 0],
            "CI high": confidence.loc[variable, 1],
            "N": int(fitted.nobs),
            "R2": fitted.rsquared,
            "Adjusted R2": fitted.rsquared_adj,
            "AIC": fitted.aic,
        })
pd.DataFrame(rows)
"""))

    cells.append(md("## 6. Diagnostics"))
    cells.append(code("""m = fits["Model 3: Extended"]
ols = sm.OLS(m.model.endog, m.model.exog).fit()
print("Breusch-Pagan:", het_breuschpagan(ols.resid, ols.model.exog))
print("Ramsey RESET:", linear_reset(ols, power=2, use_f=True))

predictors = [
    "pm25", "log_gdp", "health_expenditure_pct_gdp",
    "urban_population_pct",
]
X = sm.add_constant(analysis[predictors]).to_numpy()
pd.DataFrame({
    "Variable": ["pm25", "log_gdp", "health_expenditure_pct_gdp", "urban_population_pct"],
    "VIF": [
        variance_inflation_factor(X, i)
        for i in range(1, X.shape[1])
    ],
})
"""))

    cells.append(code("""influence = m.get_influence()
n = len(analysis)
k = m.model.exog.shape[1]
diagnostics = pd.DataFrame({
    "country_code": analysis["country_code"],
    "country": analysis["country"],
    "Cook": influence.cooks_distance[0],
    "leverage": influence.hat_matrix_diag,
    "externally_studentized": influence.resid_studentized_external,
})
print("Cook threshold:", 4 / n)
print("Cook flags:", int((diagnostics["Cook"] > 4 / n).sum()))
print("Leverage threshold:", 2 * k / n)
print("Leverage flags:", int((diagnostics["leverage"] > 2 * k / n).sum()))
diagnostics.nlargest(10, "Cook")
"""))

    cells.append(md("## 7. Influence sensitivity"))
    cells.append(code("""predictors = [
    "pm25", "log_gdp", "health_expenditure_pct_gdp",
    "urban_population_pct",
]
initial = sm.OLS(
    analysis["life_expectancy"],
    sm.add_constant(analysis[predictors]),
).fit()
cook = initial.get_influence().cooks_distance[0]
flagged = set(analysis.loc[cook > 4 / len(analysis), "country_code"])
samples = {
    "All": analysis,
    "Exclude CAF": analysis[analysis["country_code"] != "CAF"],
    "Exclude LSO": analysis[analysis["country_code"] != "LSO"],
    "Exclude NGA": analysis[analysis["country_code"] != "NGA"],
    "Exclude Cook flagged": analysis[~analysis["country_code"].isin(flagged)],
}
sensitivity = []
for name, sample in samples.items():
    fitted = sm.OLS(
        sample["life_expectancy"],
        sm.add_constant(sample[predictors]),
    ).fit(cov_type="HC3")
    ci = fitted.conf_int().loc["pm25"]
    sensitivity.append({
        "Analysis": name,
        "N": int(fitted.nobs),
        "PM2.5 coefficient": fitted.params["pm25"],
        "HC3 SE": fitted.bse["pm25"],
        "p": fitted.pvalues["pm25"],
        "CI low": ci.iloc[0],
        "CI high": ci.iloc[1],
        "R2": fitted.rsquared,
    })
pd.DataFrame(sensitivity)
"""))

    cells.append(md("## 8. Ordered figure"))
    cells.append(code("""fig, ax = plt.subplots(figsize=(9, 6))
ax.scatter(analysis["pm25"], analysis["life_expectancy"], alpha=0.65)
ax.set_xlabel("Ambient PM2.5 exposure (µg/m³)")
ax.set_ylabel("Life expectancy (years)")
ax.set_title("Ambient PM2.5 Exposure and Life Expectancy, 2019 (N=189)")
ax.grid(alpha=0.2)
plt.tight_layout()
plt.show()
"""))

    cells.append(md("""## 9. Interpretation and limitations

- Cross-sectional, country/economy-level observational analysis.
- No causal claims.
- Ecological fallacy and residual confounding acknowledged.
- Complete-case N=189; 11 observations excluded.
- Secondary enrolment: 138/200 and not included in the main model hierarchy.
- Residual non-normality and influence sensitivity limit conclusions.
- Model hierarchy is scientific/conditional, not p-value or R² selected.

## 10. Core verified findings

- PM2.5 range: Greenland 1.846401105 to Qatar 99.858534096.
- Model 1 PM2.5 coefficient -0.1398, HC3 SE 0.0645, p=0.0303, R²=0.0648.
- Model 2 coefficient 0.0201, SE 0.0235, p=0.3924, R²=0.6750.
- Model 3 coefficient 0.0093, SE 0.0272, p=0.7333, R²=0.6774."""))

    notebook = nbf.v4.new_notebook(cells=cells)
    notebook.metadata = {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3",
        },
        "language_info": {"name": "python"},
    }
    output = DELIVERABLES / "AirPollutionResearch_complete_notebook.ipynb"
    output.write_text(nbf.writes(notebook), encoding="utf-8")
    return output


def build_consolidated_markdown():
    manuscript = PROJECT / "manuscript"
    sources = [
        ("Methods", "methods_section_draft.md"),
        ("Results", "results_section_draft.md"),
        ("Discussion", "discussion_section_draft.md"),
        ("Strengths and limitations", "strengths_and_limitations.md"),
        ("Data provenance", "data_provenance.md"),
        ("Indicator metadata", "indicator_metadata.md"),
        ("Reproducibility", "reproducibility_record.md"),
        ("Final independent verification", "final_project_verification_report.md"),
    ]
    parts = [
        "# Association Between Ambient PM2.5 Air Pollution and Life Expectancy Across Countries and Economies in 2019",
        "",
        "## Research manuscript",
        "",
        "This consolidated draft is observational and cross-sectional. Results are associations, not causal effects.",
        "",
    ]
    for title, filename in sources:
        path = manuscript / filename
        if path.exists():
            parts.extend(["", f"# {title}", "", path.read_text(encoding="utf-8-sig")])
    output = DELIVERABLES / "AirPollutionResearch_consolidated.md"
    output.write_text("\n".join(parts), encoding="utf-8")


def build_latex():
    output = DELIVERABLES / "AirPollutionResearch_research_manuscript.tex"
    output.write_text(r"""\documentclass[12pt]{article}
\usepackage[margin=1in]{geometry}
\usepackage{graphicx}
\usepackage{booktabs}
\usepackage{amsmath}
\usepackage{hyperref}
\usepackage{longtable}
\usepackage{float}
\usepackage{microtype}
\setlength{\emergencystretch}{3em}
\title{Association Between Ambient PM2.5 Air Pollution and Life Expectancy Across Countries and Economies in 2019}
\author{TODO}
\date{TODO}

\begin{document}
\maketitle

\begin{abstract}
This cross-sectional, observational ecological study examines the country/economy-level association between ambient PM2.5 exposure and life expectancy in 2019. A core sample of 200 World Bank economy records had complete PM2.5 and life-expectancy observations. Three ordinary least squares models used a common complete-case sample of 189 records and heteroscedasticity-robust HC3 standard errors. In the unadjusted model, PM2.5 was negatively associated with life expectancy (coefficient -0.1398 years per 1 $\mu g/m^3$; $p=0.0303$). The association became small and statistically non-significant after adjustment for GDP per capita (coefficient 0.0201; $p=0.3924$), and remained non-significant in the extended model (coefficient 0.0093; $p=0.7333$). These results describe associations and do not establish causal effects.
\end{abstract}

\section{Introduction}
Ambient fine particulate matter (PM2.5) is a major environmental risk, and life expectancy summarizes population mortality conditions. This study examines whether country/economy-level PM2.5 exposure is associated with life expectancy in 2019.

The unit of analysis is the World Bank country/economy record. The study is ecological and cross-sectional. Associations should not be extrapolated to individuals or interpreted as causal.

\section{Methods}
\subsection{Study design and data}
The study uses 2019 observations from the World Bank World Development Indicators (WDI) and World Bank country metadata~\cite{worldbank,wbdict}. Indicators are PM2.5 exposure (EN.ATM.PM25.MC.M3), life expectancy (SP.DYN.LE00.IN), GDP per capita (NY.GDP.PCAP.CD), current health expenditure (SH.XPD.CHEX.GD.ZS), secondary enrolment (SE.SEC.ENRR), and urban population (SP.URB.TOTL.IN.ZS). The PM2.5 exposure estimates are associated with GBD 2023/IHME source documentation~\cite{ihmegbd}.

\subsection{Sample and missing data}
The core sample contains 200 World Bank economy records. GDP, health expenditure, secondary enrolment and urban population have 196, 192, 138 and 200 available records, respectively. The main three models use a common complete-case sample of 189 records. Eleven records are excluded because GDP or health-expenditure values are missing. Secondary enrolment is not included in the main models because of lower coverage.

\subsection{Statistical analysis}
Ordinary least squares regression estimated three specifications: PM2.5 alone; PM2.5 and natural-log GDP per capita; and PM2.5, log GDP, health expenditure and urban population. HC3 robust standard errors and 95\% confidence intervals are reported. Pearson and Spearman correlations were calculated. Breusch--Pagan, Ramsey RESET, VIF, residual, Cook's-distance and leverage diagnostics were assessed. Influence analyses are sensitivity checks, not deletion rules.

\section{Results}
\subsection{Descriptive results}
Mean PM2.5 exposure was 21.78 $\mu g/m^3$ (SD 14.75) for N=200 records. PM2.5 ranged from 1.846401105 in Greenland to 99.858534096 in Qatar. The Pearson correlation was -0.275 and the Spearman correlation was -0.377 across all 200 records.

\subsection{Regression results}
\begin{table}[H]
\centering
\resizebox{\textwidth}{!}{\begin{tabular}{lrrrrrr}
\toprule
Model & PM2.5 coefficient & HC3 SE & $p$ & 95\% CI & $R^2$ & N \\
\midrule
PM2.5 only & -0.1398 & 0.0645 & 0.0303 & [-0.2663, -0.0133] & 0.0648 & 189 \\
PM2.5 + log GDP & 0.0201 & 0.0235 & 0.3924 & [-0.0260, 0.0662] & 0.6750 & 189 \\
Extended & 0.0093 & 0.0272 & 0.7333 & [-0.0440, 0.0626] & 0.6774 & 189 \\
\bottomrule
\end{tabular}}
\caption{Primary ordinary least squares regression results.}
\end{table}

The unadjusted association was negative and statistically significant. It was substantially attenuated after log-GDP adjustment and remained non-significant in the extended model. Statistical significance should not be interpreted as practical importance or causality.

\begin{figure}[H]
\centering
\includegraphics[width=0.95\textwidth]{figures/01_figure1_pm25_life_expectancy.png}
\caption{Ambient PM2.5 exposure and life expectancy in 2019 (N=189). Descriptive association; not a causal estimate.}
\end{figure}

\subsection{Diagnostics}
Breusch--Pagan LM $p=0.0850$ and Ramsey RESET $p=0.5135$ did not reject their respective null hypotheses at 0.05; they do not prove assumptions. The Spearman correlation was -0.358 in the 189-record regression sample. VIF values were 1.3801 for PM2.5, 2.2658 for log GDP, 1.2682 for health expenditure and 2.0764 for urban population. Residuals were strongly non-normal (Jarque--Bera $p\approx6.49\times10^{-205}$). Cook's-distance and leverage screens identified 8 and 15 observations, respectively.

Central African Republic had 31.5 years of life expectancy in 2019, 52.3 in 2018 and 50.6 in 2020. It was retained in the primary 189-record models. Excluding it changed each PM2.5 coefficient as shown below:
\begin{table}[H]
\centering
\resizebox{\textwidth}{!}{\begin{tabular}{lrrrr}
\toprule
Model & With CAR & Without CAR & SE without CAR & $p$ without CAR \\
\midrule
PM2.5 only & -0.1398 & -0.1281 & 0.0614 & 0.0369 \\
PM2.5 + log GDP & 0.0201 & 0.0233 & 0.0234 & 0.3203 \\
Extended & 0.0093 & 0.0163 & 0.0268 & 0.5434 \\
\bottomrule
\end{tabular}}
\caption{Central African Republic sensitivity across the three models (N=189 with it included; N=188 after exclusion).}
\end{table}

Excluding all Cook-flagged observations changed the extended PM2.5 coefficient to 0.0398 (HC3 SE 0.0200, $p=0.0463$, N=181); this sensitivity result was not substituted for the primary estimate.

\section{Discussion}
The negative unadjusted association is sensitive to adjustment for GDP and becomes small and non-significant after adjustment. This pattern is compatible with substantial socioeconomic differences among economies, but it does not demonstrate that air pollution has no relationship with life expectancy or that a particular covariate is a valid adjustment set.

\subsection{Strengths}
Strengths include broad geographical coverage, retained raw/processed files, independent data audits, a common regression sample, HC3 inference and influence sensitivity.

\subsection{Limitations}
Limitations include cross-sectional ecological design, residual confounding, missing covariate data, possible selection bias, measurement/modelled exposure, residual non-normality, influential observations and possible cross-economy dependence. Central African Republic was retained despite its unusually low 2019 life expectancy and examined in sensitivity analyses. Cross-sectional association cannot establish temporal or individual-level relationships or causation.

\section{Conclusion}
Across 189 World Bank economy observations in 2019, PM2.5 had a negative unadjusted association with life expectancy that was attenuated after adjustment for GDP and remained non-significant in the extended model. The findings require cautious observational interpretation.

\section*{Data and provenance notes}
The PM2.5 WDI metadata cites GBD 2023/IHME. The upstream GBD 2023 air-pollution source covers 1990--2023 and has an IHME publication date of 2026-01-23. The 2019 observation year, WDI export update date and upstream publication date are distinct. The exact local download date and historical WDI revision identifier were not available in the retained project evidence.

\begin{thebibliography}{9}
\bibitem{worldbank}
World Bank. \emph{World Development Indicators}. \url{https://data.worldbank.org/}
\bibitem{wbdict}
World Bank. PM2.5 air pollution, mean annual exposure, indicator EN.ATM.PM25.MC.M3. Metadata glossary.
\bibitem{ihmegbd}
Global Burden of Disease Collaborative Network. \emph{Global Burden of Disease Study 2023 (GBD 2023) Air Pollution Exposure Estimates and Risk Curves 1990--2023}. IHME, 2026. DOI 10.6069/K4TW-Q814.
\end{thebibliography}
\end{document}
""", encoding="utf-8")


def main():
    (DELIVERABLES / "figures").mkdir(parents=True, exist_ok=True)
    (DELIVERABLES / "tables").mkdir(parents=True, exist_ok=True)
    (DELIVERABLES / "manuscript_drafts").mkdir(parents=True, exist_ok=True)

    for obsolete_copy in (
        DELIVERABLES / "figures" / "07_regression_residuals.png",
        DELIVERABLES / "figures" / "08_regression_residual_distribution.png",
    ):
        if obsolete_copy.exists():
            obsolete_copy.unlink()

    figure_order = [
        "figure1_pm25_life_expectancy.png",
        "figure1_pm25_life_expectancy.pdf",
        "pm25_distribution.png",
        "life_expectancy_distribution.png",
        "pm25_life_expectancy_scatter.png",
        "extended_model_residual_diagnostics.png",
        "cooks_distance.png",
    ]
    for index, name in enumerate(figure_order, 1):
        source = PROJECT / "figures" / name
        if source.exists():
            shutil.copy2(source, DELIVERABLES / "figures" / f"{index:02d}_{name}")

    table_order = [
        "table1_descriptive_statistics.csv",
        "table2_correlations.csv",
        "table3_publication_regression.csv",
        "table3_regression_results.csv",
        "table3_model_summary.csv",
        "table4_influence_sensitivity.csv",
        "independent_coverage_audit.csv",
        "independent_range_audit.csv",
        "independent_model_replication.csv",
        "extended_model_vif.csv",
        "predictor_correlations.csv",
        "extended_model_test_diagnostics.csv",
        "extended_influence_sensitivity.csv",
        "independent_research_dataset.csv",
        "extended_model_excluded.csv",
        "extended_model_influence.csv",
    ]
    for index, name in enumerate(table_order, 1):
        source = PROJECT / "results" / name
        if source.exists():
            shutil.copy2(source, DELIVERABLES / "tables" / f"{index:02d}_{name}")

    md_order = [
        "methods_section_draft.md",
        "results_section_draft.md",
        "discussion_section_draft.md",
        "strengths_and_limitations.md",
        "data_provenance.md",
        "indicator_metadata.md",
        "reproducibility_record.md",
        "final_project_verification_report.md",
        "project_audit_report.md",
        "figure1_caption.md",
        "table3_publication_regression.md",
    ]
    for index, name in enumerate(md_order, 1):
        source = PROJECT / "manuscript" / name
        if source.exists():
            shutil.copy2(source, DELIVERABLES / "manuscript_drafts" / f"{index:02d}_{name}")

    build_notebook()
    build_consolidated_markdown()
    build_latex()

    manifest = DELIVERABLES / "DELIVERABLES_MANIFEST.txt"
    lines = [
        "Complete project deliverables",
        f"Project: {PROJECT}",
        "",
        "Primary monolithic notebook:",
        "- AirPollutionResearch_complete_notebook.ipynb",
        "",
        "Consolidated manuscript:",
        "- AirPollutionResearch_consolidated.md",
        "- AirPollutionResearch_research_manuscript.tex",
        "",
        "Ordered folders:",
        "- manuscript_drafts/: ordered source Markdown drafts",
        "- tables/: ordered publication/current tables",
        "- figures/: ordered publication/diagnostic figures (the old 196-record residual and distribution copies are excluded)",
        "",
        "The notebook reproduces core analyses from retained project files.",
        "The folder copies preserve original files and do not delete source outputs.",
    ]
    manifest.write_text("\n".join(lines), encoding="utf-8")
    print("Created deliverables in", DELIVERABLES)


if __name__ == "__main__":
    main()
