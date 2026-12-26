# 3. Methods

## 3.1 Study design

This study used a cross-sectional ecological design to examine the association between ambient fine particulate matter (PM2.5) exposure and life expectancy across World Bank economy records in 2019. The year 2019 was selected as a pre-COVID-19 baseline.

The unit of analysis was the World Bank economy record. Consequently, the findings describe relationships between country-level indicators and should not be interpreted as individual-level relationships.

## 3.2 Data sources

Data were obtained from the World Bank's World Development Indicators (WDI) database. Six indicators were considered for the analysis:

| Variable | World Bank indicator code | Measurement |
|---|---|---|
| PM2.5 exposure | EN.ATM.PM25.MC.M3 | Micrograms per cubic metre (µg/m³) |
| Life expectancy | SP.DYN.LE00.IN | Years |
| GDP per capita | NY.GDP.PCAP.CD | Current US dollars |
| Health expenditure | SH.XPD.CHEX.GD.ZS | Percentage of GDP |
| Secondary school enrolment | SE.SEC.ENRR | Gross enrolment ratio (%) |
| Urban population | SP.URB.TOTL.IN.ZS | Percentage of population |

The original indicator files and their associated metadata were retained in the project directory. Indicator definitions and source information are documented separately in `manuscript/indicator_metadata.md` and `manuscript/data_provenance.md`.

## 3.3 Study population and analytical sample

The initial core dataset contained 200 World Bank economy records with complete PM2.5 and life expectancy observations for 2019.

Additional socioeconomic indicators had varying levels of coverage. GDP per capita was available for 196 records, health expenditure for 192 records, secondary school enrolment for 138 records and urban population for all 200 records.

The three regression models were estimated using a common complete-case sample of 189 records. This sample had non-missing values for all variables required by the extended regression model: PM2.5 exposure, life expectancy, GDP per capita, health expenditure and urban population.

Records were not automatically removed because of extreme values or influence-diagnostic thresholds.

## 3.4 Data preparation and quality assurance

The downloaded World Bank CSV files were imported into Python using pandas. Some indicators came from the World Bank API, and all files were processed to extract the 2019 observations and retain the economy codes and names required for merging.

Datasets were merged using the World Bank economy code as the identifier. This approach allowed records to be matched consistently across indicators.

An independent data-quality audit examined:
- The number of records and unique economy codes.
- Missing and duplicate identifiers.
- Matching between the core, GDP and additional-indicator datasets.
- Missing-value coverage for each variable.
- Numerical ranges and potentially unusual observations.
- The number of complete cases available for each model.

No observations were automatically deleted solely because they were flagged during numerical or influence screening.

## 3.5 Statistical analysis

All statistical analyses were conducted in Python.

### 3.5.1 Descriptive and correlation analysis

Descriptive statistics were used to examine the distribution and coverage of the study variables.

Pearson's correlation coefficient was calculated to assess the linear association between PM2.5 exposure and life expectancy. Spearman's rank correlation coefficient was also calculated to assess the monotonic association without requiring a linear relationship.

### 3.5.2 Regression models

Ordinary least squares (OLS) regression was used to estimate country/economy-level associations between PM2.5 exposure and life expectancy.

Three models were organized as an analytical hierarchy:

**Model 1: Unadjusted association** — life expectancy regressed on PM2.5 alone. This is the descriptive cross-economy association, not a causal estimate.

**Model 2: Economic adjustment** — PM2.5 and the natural logarithm of GDP per capita. GDP was log-transformed to represent its skewed distribution and diminishing-scale relationship with life expectancy.

**Model 3: Extended adjustment** — PM2.5, log GDP, current health expenditure (% GDP) and urban population (% of total population).

The models are presented in this order because they answer progressively conditional association questions; none is selected because it produces the smallest PM2.5 p-value or largest R-squared. Model 1 is the unadjusted descriptive reference, while Models 2 and 3 show how the estimate changes with the stated covariates. This cross-sectional analysis does not identify causal effects, and covariate adjustment does not eliminate residual confounding or guarantee that a covariate is a pre-exposure confounder.

All three models were fit to the same 189 complete observations so their coefficients and fit statistics refer to the same sample. The common sample excludes 11 records with missing GDP or health expenditure; no record was dropped for its PM2.5 or life-expectancy value. Secondary enrolment was not added to these models because coverage is 138/200, and only 136 records are complete for a model requiring that variable alongside the other covariates.

### 3.5.3 Robust standard errors

HC3 heteroscedasticity-robust standard errors were used for regression inference. Regression coefficients, robust standard errors, p-values and 95% confidence intervals were reported.

The statistical significance threshold was set at 0.05. Statistical significance was not treated as evidence of causation.

## 3.6 Model diagnostics and sensitivity analysis

The extended regression model was assessed using diagnostic procedures. The Breusch–Pagan test screened for heteroscedasticity; Ramsey RESET and a quadratic PM2.5 term screened for functional-form departures; VIFs assessed predictor collinearity; and residual plots and the Jarque–Bera test assessed residual shape. HC3 standard errors were used regardless of the heteroscedasticity-test result.

Cook's distance and leverage were calculated for the extended model. The reference thresholds `4/n` and `2k/n` are screening heuristics, not deletion rules. All 189 observations were retained in the main models.

Sensitivity analyses excluded individual high-influence records and all Cook's-distance-flagged records in turn. They are reported as sensitivity checks only, not replacements for the full-sample estimate. Durbin–Watson is not interpreted because a cross-section has no natural observation order.

## 3.7 Missing data

The main dataset had complete PM2.5 and life expectancy observations. Missing socioeconomic covariate values reduced the sample available for adjusted regression models.

Complete-case analysis was used for the regression models, with a common sample of 189 records. No imputation was performed.

The potential for bias arising from incomplete covariate coverage and non-random missingness is acknowledged as a study limitation.

## 3.8 Reproducibility

The project maintains separate directories for raw data, processed datasets, analysis scripts, figures, statistical outputs and manuscript files.

Python scripts used for data preparation, independent quality assurance, model estimation, replication and diagnostics are retained in the `src/` directory. Generated datasets, tables and diagnostic outputs are stored in `data/processed/`, `results/` and `figures/`.

The project also uses Git for version control. Package dependencies, source files and generated outputs are retained so that the 2019 analysis can be reproduced from the project workspace.