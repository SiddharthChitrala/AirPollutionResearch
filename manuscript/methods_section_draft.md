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

The downloaded World Bank CSV files were imported into Python using pandas. The files were processed to extract the 2019 observations and retain the economy codes and names required for merging.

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

Ordinary least squares (OLS) regression was used to estimate the association between PM2.5 exposure and life expectancy.

Three models were specified:

**Model 1: Unadjusted model**

Life expectancy was regressed on PM2.5 exposure alone.

**Model 2: GDP-adjusted model**

The model included PM2.5 exposure and the natural logarithm of GDP per capita. GDP per capita was log-transformed to represent its potentially nonlinear relationship with life expectancy and reduce the influence of its highly skewed distribution.

**Model 3: Extended adjusted model**

The model included PM2.5 exposure, log-transformed GDP per capita, health expenditure as a percentage of GDP and urban population as a percentage of the total population.

All three models used the same 189 complete observations to support comparison of their estimates and fit statistics.

### 3.5.3 Robust standard errors

HC3 heteroscedasticity-robust standard errors were used for regression inference. Regression coefficients, robust standard errors, p-values and 95% confidence intervals were reported.

The statistical significance threshold was set at 0.05. Statistical significance was not treated as evidence of causation.

## 3.6 Model diagnostics and sensitivity analysis

The extended regression model was assessed using diagnostic procedures.

The Breusch–Pagan test was used to examine evidence of heteroscedasticity. The Ramsey RESET test was used to assess potential functional-form misspecification. Variance inflation factors (VIFs) were examined to assess multicollinearity.

Residual diagnostics and Cook's distance were used to identify potentially influential observations. Observations flagged by influence diagnostics were retained in the primary analysis.

Sensitivity analyses examined changes in the PM2.5 coefficient after excluding selected influential observations. These analyses were treated as exploratory and were not used to replace the primary full-sample estimate.

## 3.7 Missing data

The main dataset had complete PM2.5 and life expectancy observations. Missing socioeconomic covariate values reduced the sample available for adjusted regression models.

Complete-case analysis was used for the regression models, with a common sample of 189 records. No imputation was performed.

The potential for bias arising from incomplete covariate coverage and non-random missingness is acknowledged as a study limitation.

## 3.8 Reproducibility

The project maintains separate directories for raw data, processed datasets, analysis scripts, figures, statistical outputs and manuscript files.

Python scripts used for data preparation, independent quality assurance, model estimation, replication and diagnostics are retained in the `src/` directory. Generated datasets, tables and diagnostic outputs are stored in `data/processed/`, `results/` and `figures/`.

The project also uses Git for version control.

Before publication, the exact Python and package versions, data retrieval date and complete execution instructions should be recorded to support independent reproduction.