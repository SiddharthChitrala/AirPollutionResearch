# Association Between Ambient PM2.5 Air Pollution and Life Expectancy Across Countries and Economies in 2019

## Research manuscript

This consolidated draft is observational and cross-sectional. Results are associations, not causal effects.


# Methods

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

# Results

# 4. Results

## 4.1 Study sample and data completeness

The initial analytical dataset comprised 200 World Bank economy records for 2019. All records contained observations for mean annual PM2.5 exposure and life expectancy at birth. GDP per capita was available for 196 records, health expenditure for 192 records, secondary school enrolment for 138 records, and urban population for all 200 records.

The complete-case sample for the extended regression models consisted of 189 observations. No observations were automatically excluded on the basis of outlier or influence diagnostics.

## 4.2 Unadjusted association

The unadjusted regression model identified a negative association between PM2.5 exposure and life expectancy (coefficient = -0.1398 years per 1 µg/m³ increase in PM2.5; HC3 robust SE = 0.0645; p = 0.0303; 95% CI: -0.2663 to -0.0133).

The model explained approximately 6.48% of the observed variation in life expectancy (R² = 0.0648).

## 4.3 Socioeconomically adjusted associations

After adjustment for the natural logarithm of GDP per capita, the estimated PM2.5 coefficient changed direction and was not statistically distinguishable from zero (coefficient = 0.0201 years per 1 µg/m³; HC3 robust SE = 0.0235; p = 0.3924; 95% CI: -0.0260 to 0.0662).

This model had an R² of 0.6750 and an adjusted R² of 0.6715.

In the extended model, which additionally included health expenditure as a percentage of GDP and urban population as a percentage of the total population, the PM2.5 coefficient was 0.0093 years per 1 µg/m³ (HC3 robust SE = 0.0272; p = 0.7333; 95% CI: -0.0440 to 0.0626). The interval includes both negative and positive associations and is too wide to rule out modest associations in either direction.

After excluding Central African Republic, the PM2.5 coefficient was -0.1281 in Model 1 (N = 188; HC3 robust SE = 0.0614; p = 0.0369; 95% CI: -0.2485 to -0.0078), 0.0233 in Model 2 (N = 188; HC3 robust SE = 0.0234; p = 0.3203; 95% CI: -0.0226 to 0.0692), and 0.0163 in Model 3 (N = 188; HC3 robust SE = 0.0268; p = 0.5434; 95% CI: -0.0362 to 0.0688).

The extended model had an R² of 0.6774, an adjusted R² of 0.6704, and an AIC of 1119.23. The GDP-adjusted model had AIC 1116.62. Adding health expenditure and urban population increased R² by 0.0024, decreased adjusted R² by 0.0011, and increased AIC by 2.61. These fit statistics are descriptive comparisons, not a basis for selecting a model as causal or for selecting the PM2.5 result by significance.

## 4.4 Model diagnostics and influential observations

The Breusch–Pagan LM test returned p = 0.085 (F-test p = 0.0848), and the Ramsey RESET test returned p = 0.5135. Neither test rejected its null at the 5% level; this does not establish homoscedasticity or correct functional form. In an additional HC3 quadratic-term sensitivity check, the PM2.5-squared coefficient was -0.00151 (SE = 0.00171; p = 0.376; 95% CI: -0.00486 to 0.00184). HC3 standard errors were used for all reported regression inference.

The residuals were markedly non-normal by the Jarque–Bera test (statistic = 940.32, p = 6.49 × 10⁻²⁰⁵), including a large negative residual for the Central African Republic. Non-normality does not alone invalidate OLS point estimates, but it reinforces the need to report robust inference and influence sensitivity.

Eight observations exceeded the heuristic Cook's-distance threshold of 4/n = 0.0212; 15 exceeded the leverage screening threshold of 2k/n = 0.0529. None was removed from the full-sample models. Excluding all eight Cook-flagged observations changed the PM2.5 estimate to 0.0398 (HC3 SE = 0.0200; p = 0.0463; 95% CI: 0.0007 to 0.0790; N = 181), showing sensitivity to influential cases. The flagged-case result is not substituted for the main estimate.

## 4.5 Practical scale

A 10 µg/m³ difference in PM2.5 corresponds to an unadjusted fitted difference of -1.40 years (95% CI: -2.66 to -0.13) in Model 1. In Model 3, the corresponding conditional fitted difference is +0.09 years (95% CI: -0.44 to +0.63). These are cross-sectional model contrasts, not effects of changing exposure. Statistical significance in Model 1 does not establish a large or causal effect, while the wide Model 3 interval means that a small positive or negative association remains compatible with these data.

## 4.6 Summary of findings

The unadjusted analysis indicated a negative association between country-level PM2.5 exposure and life expectancy in 2019. However, the estimated association was substantially attenuated and became statistically non-significant after adjustment for GDP per capita. It remained non-significant in the extended model.

These findings indicate that the observed unadjusted relationship is sensitive to socioeconomic adjustment. Because this was an observational, cross-sectional, country-level analysis, the results should not be interpreted as evidence of causation or as relationships applying directly to individuals.

# Discussion

# 5. Discussion

## 5.1 Principal findings

This study examined the cross-sectional association between ambient fine particulate matter (PM2.5) exposure and life expectancy across 189 World Bank economy records in the common complete-case sample for 2019. The unadjusted analysis identified a statistically significant negative association between PM2.5 exposure and life expectancy. However, the estimated association became smaller and statistically non-significant after adjustment for GDP per capita.

In the extended model, which additionally included health expenditure and urban population, the PM2.5 coefficient remained close to zero and statistically non-significant. These findings suggest that the observed unadjusted relationship was substantially attenuated after accounting for differences in economic development and other country-level characteristics included in the models.

## 5.2 Interpretation of the adjusted results

The difference between the unadjusted and adjusted estimates is an important finding. Countries with higher PM2.5 exposure may also differ in economic development, healthcare resources, urbanisation and other characteristics associated with population health.

GDP per capita was positively associated with life expectancy in both adjusted models. Its inclusion substantially increased the explanatory power of the regression models compared with the PM2.5-only model. This indicates that economic differences accounted for a considerable proportion of the variation in life expectancy in this dataset.

However, the disappearance of a statistically significant PM2.5 coefficient after adjustment should not be interpreted as evidence that air pollution has no relationship with health. The coefficient represents a conditional association within the specified model, and its interpretation depends on the variables included, their measurement and the assumptions of the regression analysis.

## 5.3 Model diagnostics and sensitivity analysis

The Breusch–Pagan and Ramsey RESET tests did not reject their null hypotheses at the 5% level, but these results do not prove constant variance or correct functional form. The residuals were strongly non-normal by the Jarque–Bera test and included a large negative residual; HC3 standard errors address heteroscedasticity in the covariance estimate but do not cure misspecification or influential observations.

Eight records exceeded the heuristic Cook's-distance threshold and 15 exceeded the leverage screen. None was automatically removed. Central African Republic had 31.5 years of life expectancy in 2019 (52.3 in 2018 and 50.6 in 2020) and was retained in the main models. Excluding Central African Republic gave a coefficient of 0.0163 (p = 0.543) in the extended model, compared with 0.0093 (p = 0.733) with it included. Excluding all Cook-flagged records changed the PM2.5 estimate from +0.0093 (p = 0.733) to +0.0398 (p = 0.046; N = 181). This sensitivity, including the borderline p-value, warrants emphasis and is not a reason to select the reduced-sample estimate. The 189-case full-sample models remain the reference, with all sensitivity results disclosed.

## 5.4 Strengths of the study

An important strength is the use of publicly available World Bank indicators and a documented data-processing workflow. The analysis also included an independent data-quality audit and an independent replication of the regression models.

Using a common complete-case sample of 189 observations for the three regression models made their fit statistics and coefficient estimates more directly comparable. The study also reported robust standard errors and conducted diagnostic and sensitivity analyses rather than relying exclusively on the initial regression results.

## 5.5 Limitations

Several limitations should be considered when interpreting these findings.

First, the study uses cross-sectional data for a single year. It cannot establish temporal relationships or determine whether changes in PM2.5 exposure precede changes in life expectancy.

Second, the analysis is ecological and uses country-level observations. Relationships observed between economies cannot be assumed to represent relationships between individuals within those economies.

Third, the analysis may be affected by residual confounding. Factors such as age structure, smoking prevalence, healthcare access, environmental conditions, income inequality and other determinants of population health were not all included in the models.

Fourth, some indicators had incomplete coverage. Secondary school enrolment was available for only 138 of the 200 records, so it was not included in the extended regression model. The extended model therefore does not account for every socioeconomic factor originally considered.

Fifth, complete-case analysis reduces the extended-model sample to 189 observations. If records with missing values differ systematically from those with complete data, the estimates may be affected by selection bias. Central African Republic is retained in the main models despite its unusually low 2019 life expectancy of 31.5 years (52.3 in 2018 and 50.6 in 2020); this observation was therefore examined in model sensitivity analyses rather than excluded automatically.

Finally, the analysis relies on published country-level indicators. Differences in measurement methods, estimation procedures and data availability across economies may affect comparability.

## 5.6 Implications and future research

The findings highlight the importance of considering economic and socioeconomic differences when examining country-level relationships between air pollution and life expectancy. Future research could use multiple years of data to investigate changes over time, apply panel-data methods, and incorporate additional health, demographic and environmental variables.

Further work could also investigate missing-data patterns, assess alternative model specifications and examine whether the relationship differs across income groups or geographic regions. Such analyses would help establish whether the patterns observed in this 2019 cross-sectional dataset are consistent across different settings and periods.

## 5.7 Overall interpretation

In this 2019 cross-sectional analysis, PM2.5 exposure showed a negative unadjusted association with life expectancy. The association was substantially attenuated and became statistically non-significant after adjustment for GDP per capita and, in the extended model, health expenditure and urban population. These results demonstrate the importance of socioeconomic context in interpreting country-level associations. They do not establish a causal effect of PM2.5 exposure on life expectancy.

# Strengths and limitations

# Strengths and Limitations

## Strengths

1. **Broad geographical coverage:** The core dataset includes 200 World Bank economy records, providing a broad cross-sectional comparison.
2. **Multiple indicators:** The analysis combines ambient PM2.5 exposure, life expectancy, GDP per capita, health expenditure and urban population.
3. **Reproducible analysis:** Data preparation, quality checks, regression models and diagnostic procedures are implemented using documented Python scripts.
4. **Independent verification:** The research dataset was independently audited, and a separate verification script confirmed that the reconstructed dataset contained identical values and complete-case observations.
5. **Robust statistical inference:** HC3 heteroscedasticity-robust standard errors and confidence intervals were used for regression inference.
6. **Sensitivity analysis:** Influential observations were examined to assess the stability of the extended regression results.

## Limitations

### 1. Ecological study design

The analysis uses country/economy-level observations rather than individual-level data. Consequently, the observed associations cannot be assumed to apply to individuals. This creates a risk of ecological fallacy.

### 2. Cross-sectional analysis

The study examines one reference year, 2019. It cannot establish temporal relationships or demonstrate that changes in PM2.5 exposure cause changes in life expectancy.

### 3. Residual confounding

GDP per capita, health expenditure and urban population do not capture every factor associated with population health. Potentially important omitted variables include smoking prevalence, healthcare access, demographic structure, nutrition, education and other environmental exposures.

### 4. Missing data

The availability of indicators differs across economies. Secondary school enrolment is available for only 138 of the 200 core records. The adjusted models use 189 complete cases, meaning 11 records are excluded from those models. Complete-case analysis may introduce selection bias if missingness is systematic.

### 5. Influential observations

The extended model identifies several observations with relatively high Cook's distances. Sensitivity analysis shows that the estimated PM2.5 coefficient changes when influential observations are excluded. The full-sample model should therefore remain transparently reported, alongside sensitivity results.

### 6. Model specification

The estimated PM2.5 association changes after adjustment for socioeconomic variables. Results may depend on the choice of covariates, functional form and other modelling assumptions. The analysis should not interpret statistical non-significance as evidence that PM2.5 has no health effect.

### 7. Data source and measurement limitations

The indicators are obtained from the World Bank's World Development Indicators. Estimates may involve modelling, revisions and differences in underlying data collection methods. The reference year and the vintage of the downloaded indicator data should be distinguished clearly. The 200 records are World Bank country/economy observations, not 200 sovereign states.

### 8. Residual shape and cross-economy dependence

The extended-model residuals are strongly non-normal and include an influential negative residual. HC3 standard errors do not remedy model misspecification or influential observations. The analysis also does not model spatial or regional dependence among economies; the reported robust standard errors may not account for all forms of cross-sectional dependence.

### 9. Data-vintage traceability

The retained WDI PM2.5 and life-expectancy exports record a last-updated date of 2026-12-16, but the local download date and historical WDI revision identifier are unknown. Computational reproduction from the retained files is possible, but exact reproduction of the original remote acquisition event is not.

## Overall interpretation

This study identifies a negative unadjusted country/economy-level association between ambient PM2.5 exposure and life expectancy in 2019. The association is attenuated and statistically non-significant after adjustment for the socioeconomic variables included in the regression models.

The findings should be interpreted as observational evidence of cross-sectional associations, not as causal estimates. Further research using longitudinal data, more detailed confounder information and individual-level health data would help investigate these relationships further.

# Data provenance

# Data Provenance and Preparation

## 1. Study Details

- **Study topic:** Association between ambient PM2.5 air pollution and life expectancy.
- **Study year:** 2019.
- **Study design:** Cross-sectional, country/economy-level observational analysis.
- **Geographical coverage:** World Bank country/economy records with available data.
- **Original research dataset:** 200 observations.
- **Final extended analysis sample:** 189 complete observations.
- **Excluded observations:** 11.
- **Audit date:** 25 December 2026.
- **Primary data provider:** World Bank.
- **Database:** World Development Indicators (WDI).

The year 2019 was selected as a pre-pandemic baseline for examining the relationship between ambient air pollution and life expectancy.

## 2. Data Sources

All six indicators were obtained from the World Bank's World Development Indicators database.

| Variable | World Bank indicator code | Unit |
|---|---|---|
| Ambient PM2.5 exposure | EN.ATM.PM25.MC.M3 | µg/m³ |
| Life expectancy at birth | SP.DYN.LE00.IN | Years |
| GDP per capita | NY.GDP.PCAP.CD | Current US dollars |
| Current health expenditure | SH.XPD.CHEX.GD.ZS | % of GDP |
| Gross secondary school enrolment | SE.SEC.ENRR | % gross |
| Urban population | SP.URB.TOTL.IN.ZS | % of population |

### Official data resources

- World Bank Data Portal: https://data.worldbank.org/
- World Bank Indicators API: https://api.worldbank.org/v2/
- World Bank API documentation: https://datahelpdesk.worldbank.org/knowledgebase/topics/125589-developer-information

## 3. Retrieval files and data vintage

The retained PM2.5 and life-expectancy sources are World Bank WDI wide-format CSV exports. Each export has four preamble rows before its data header and records `Data Source = World Development Indicators` and `Last Updated Date = 2026-12-16`. This is the update date embedded in the export; it is not evidence of the date the local file was downloaded.

GDP per capita, the three additional indicators, and several indicator metadata files were obtained using the World Bank Indicators API v2 scripts retained in `src/`. The API calls request 2019 values and set `per_page=20000`; the retained CSV products are preserved, but the exact request/download timestamp and original JSON response bodies are not recorded.

The observed year (2019), the database update date (where present), the underlying source's publication/access dates, and the local download date are distinct. The local download date is unknown and is not inferred from file-system modification times. The local files and their SHA-256 hashes are retained for computational reproducibility.

The API documents year-specific requests and pagination. A representative request is:

`https://api.worldbank.org/v2/country/all/indicator/SP.DYN.LE00.IN?date=2019&format=json&per_page=20000`

## 4. Data Preparation

The datasets were prepared and combined using Python and pandas.

The preparation process consisted of the following steps:

1. Downloaded the relevant World Bank indicator datasets.
2. Extracted the observations corresponding to 2019.
3. Selected country/economy records using World Bank country metadata.
4. Standardised country identifiers using country codes.
5. Checked the source datasets for duplicate country codes.
6. Merged the datasets using country codes.
7. Inspected missing values in the merged dataset.
8. Calculated the natural logarithm of GDP per capita for regression analysis.
9. Constructed a complete-case dataset for the extended regression models.
10. Saved the processed datasets for subsequent statistical analysis.

Country codes were used as the matching identifier to avoid relying on country names, which can vary between datasets.

## 5. Dataset Structure

The original research dataset contained 200 observations.

The GDP dataset contained the following variables:

- Country code
- Country name
- PM2.5 exposure
- Life expectancy
- GDP per capita

The additional dataset contained:

- Country code
- Current health expenditure
- Secondary school enrolment
- Urban population

The datasets were merged while retaining the original 200 research observations. These are World Bank country/economy records, not a sample of 200 sovereign countries: the preparation script filters using the World Bank metadata region field, and the sample includes economies/territories such as Greenland.

The merge validation identified no unmatched research records and no duplicate country codes in either input dataset.

## 6. Missing-Data Handling

Missing observations were examined before conducting the regression analysis.

### 6.1 Missing values in the original research dataset

| Variable | Missing observations |
|---|---:|
| PM2.5 exposure | 0 |
| Life expectancy | 0 |
| GDP per capita | 4 |

### 6.2 Missing values in the additional dataset

| Variable | Missing observations |
|---|---:|
| Current health expenditure | 24 |
| Secondary school enrolment | 72 |
| Urban population | 0 |

These missing-value counts refer to the respective input datasets, not necessarily to the same 200 research observations.

### 6.3 Complete-case analysis

The extended regression models required non-missing values for:

- Life expectancy
- PM2.5 exposure
- GDP per capita
- Current health expenditure
- Urban population

The original research dataset contained 200 observations.

After merging the additional variables, 11 observations were excluded from the extended complete-case analysis.

The final analysis sample therefore contained 189 observations.

Four observations lacked GDP per capita data, eight lacked health expenditure data, and one observation was missing both variables.

No imputation was performed for these missing values in the extended analysis.

### 6.4 Secondary school enrolment

Secondary school enrolment was not included in the main regression models because its coverage was substantially lower.

Only 138 of the original 200 research observations had available secondary enrolment data.

Including this variable would have substantially reduced the available sample and made comparisons between the main regression models less consistent.

## 7. Data Quality and Reproducibility Checks

A separate Python script, `src/data_quality_audit.py`, was developed to verify the processed datasets.

The audit performed the following checks:

- Required columns were present.
- Duplicate country codes were identified.
- Missing values were counted.
- Dataset merges were validated.
- The number of unmatched research records was checked.
- Complete-case observations were reconstructed.
- Minimum and maximum values were inspected.
- India and United Kingdom observations were checked.

### 7.1 Data quality audit results

| Quality check | Result |
|---|---:|
| Original research observations | 200 |
| Final complete observations | 189 |
| Excluded observations | 11 |
| Duplicate GDP dataset country codes | 0 |
| Duplicate additional dataset country codes | 0 |
| Unmatched research records | 0 |
| Final complete-case observations | 189 |

The final analysis sample contained no missing values in the variables required for the extended regression models.

### 7.2 Verified variable ranges

The following minimum and maximum values were independently recalculated from the 200-observation research dataset (`results/independent_research_dataset.csv`).

| Variable | Minimum | Economy | Maximum | Economy |
|---|---:|---|---:|---|
| PM2.5 (µg/m³) | 1.846401 | Greenland | 99.858534 | Qatar |
| Life expectancy (years) | 31.530 | Central African Republic | 86.151 | Monaco |
| GDP per capita (current US$) | 234.31 | Burundi | 197,142.55 | Monaco |
| Health expenditure (% GDP) | 2.127126 | Bangladesh | 22.222940 | Tuvalu |
| Secondary enrolment (%) | 20.192880 | Chad | 156.635380 | Belgium |
| Urban population (%) | 13.927827 | Papua New Guinea | 100.000000 | Bahrain |

GDP per capita was transformed using the natural logarithm for regression analysis. The ranges above report the original GDP per capita values, not the transformed values.

The gross secondary enrolment ratio can exceed 100% because it includes enrolled students regardless of age. An urban population value of 100% is also possible under the national urban classification.

These numerical checks identify observed ranges and potential unusual values; they do not independently establish the scientific accuracy of every observation.

### 7.3 India and United Kingdom verification

The following observations were identified in the processed dataset:

| Variable | India | United Kingdom |
|---|---:|---:|
| PM2.5 (µg/m³) | 53.598149 | 10.289071 |
| Life expectancy (years) | 70.746000 | 81.369122 |
| GDP per capita (US$) | 2,041.428637 | 43,361.299804 |
| Health expenditure (% GDP) | 2.952998 | 9.979541 |
| Urban population (%) | 33.813958 | 82.669942 |

These values were also inspected against the downloaded source datasets.

### 7.4 Audit output

The audit report was saved at:

`results/data_quality_audit.txt`

The original downloaded datasets were retained separately from the processed datasets to support reproducibility.

## 8. Data Storage and Project Organisation

The project separates retained source files (`data/raw/`), reproducible processed datasets (`data/processed/`), scripts (`src/`), results, figures and manuscript documents. The expanded master pipeline rebuilds the two processed datasets from the retained local files and then runs the documented analyses. It does not download or replace raw data.

All original raw files are retained. Two short-name files (`pm25_worldbank.csv` and `life_expectancy_worldbank.csv`) are byte-identical aliases of the corresponding WDI exports. The raw-source inventory contains 14 files; its SHA-256 values are recorded in `results/source_file_inventory.txt`. A pre-audit manifest in `results/pre_audit_sha256.csv` records hashes for all 97 files present before audit-generated changes, linked to Git commit `821e650f77feaad08351068834e7b23ce847c468`.

## 8.1 Source metadata and vintage verification

Both retained WDI bulk exports identify `Data Source = World Development Indicators` and `Last Updated Date = 2026-12-16`. They contain annual rows for 1960–2025; this export update date is not the study observation year or the local download date.

The PM2.5 WDI metadata identifies `EN.ATM.PM25.MC.M3`, a unit of micrograms per cubic metre, and cites the Global Burden of Disease Study 2023 (GBD 2023) air-pollution estimates. The upstream GHDx record describes global estimates for 1990–2023, identifies IHME as publisher and records publication year 2026, publication date 2026-01-23 and DOI `10.6069/K4TW-Q814`. Its embedded `date accessed: 2026-04-03` is part of the World Bank source-description metadata; it is not evidence of this project's download date. The WDI page and GHDx record were checked against the retained metadata.

The other retained indicator metadata identify: UN Population Prospects, national statistical offices and Eurostat for life expectancy; national accounts/national statistical organisations, OECD files and World Bank estimates for GDP; WHO's Global Health Expenditure Database for health expenditure; UNESCO Institute for Statistics for secondary enrolment; and UN World Urbanization Prospects for urban population. Embedded source access/publication dates describe those upstream source records, not necessarily the retrieval date of the local file.

The exact local download date and a historical WDI revision identifier are not available. Therefore, computational reproduction from the retained local files is possible, but exact reproduction of the original remote download event or a later WDI vintage is not established. The complete World Bank metadata audit is in `manuscript/indicator_metadata_audit_v2.md`.

## 9. Important Methodological Limitations

### 9.1 Cross-sectional design

The study uses observations from a single year, 2019.

Therefore, the analysis identifies statistical associations between country-level variables but cannot establish temporal relationships or causality.

### 9.2 Ecological analysis

The observations represent countries and economies rather than individuals.

Country-level associations should not be interpreted as individual-level relationships. For example, the results cannot establish that an individual exposed to higher PM2.5 will necessarily have a shorter life expectancy.

### 9.3 Measurement limitations

Ambient PM2.5 estimates are modelled indicators and may differ in accuracy and availability across geographical regions.

Life expectancy estimates are also subject to differences in national statistical systems, data availability and estimation methods.

### 9.4 Missing-data limitations

The extended analysis excludes 11 observations because of missing GDP or health-expenditure values.

If the availability of these indicators is systematically related to economic development, health systems or other country characteristics, the complete-case sample may not fully represent all countries and economies.

### 9.5 Potential confounding

Life expectancy is influenced by many factors beyond air pollution.

Potentially relevant factors include:

- Income and economic development.
- Healthcare expenditure and healthcare access.
- Urbanisation.
- Education.
- Nutrition.
- Smoking and other behavioural risk factors.
- Environmental and socioeconomic conditions.

The inclusion of GDP, health expenditure and urbanisation helps account for some country-level differences, but substantial residual confounding may remain.

### 9.6 Influential observations

Diagnostic analysis identified several observations with potentially influential regression characteristics.

Sensitivity analyses were conducted to assess the stability of the estimated PM2.5 coefficient.

Influential observations were not automatically removed from the primary analysis. The three regression models use the common 189-case complete sample; the original 200-record sample remains the basis for core descriptive coverage and ranges.

### 9.7 Database revisions

Historical World Bank estimates may be revised when source data, estimation methods or database versions are updated. The retained PM2.5 and life-expectancy exports record a WDI update date of 2026-12-16, but no historical revision identifier or local download date is recorded.

The exact retained files and their SHA-256 hashes are available in `results/source_file_inventory.txt`. File-system modification times are not treated as proof of download dates.

### 9.8 Statistical and dependence limitations

The extended-model residuals are strongly non-normal and include influential observations. HC3 inference, diagnostic tests and sensitivity checks are reported, but these do not correct omitted-variable bias, functional-form misspecification or cross-economy dependence. Spatial or regional dependence was not modelled, so conventional HC3 standard errors may not capture all dependence in the cross-section.

## 10. Reproducibility Statement

The analysis was conducted using Python in a local Visual Studio Code environment.

Raw datasets, processed datasets, analysis scripts, statistical outputs, figures and audit reports are maintained separately within the project directory.

The expanded `src/run_research_pipeline.py` rebuilds the processed datasets from retained local source files and regenerates the audit, analyses, tables and figures. The original raw datasets are retained and were not changed by the pipeline. The pre-audit hash manifest records the initial files and Git baseline.

This supports computational reproduction from the local files. It does not reproduce the original remote download event: exact local retrieval dates, historical API responses and database revision identifiers are not available. Any later source-file updates must be separately downloaded, versioned and documented.

## 11. References and Documentation

1. World Bank. World Development Indicators. https://data.worldbank.org/
2. World Bank. Indicators API Documentation. https://datahelpdesk.worldbank.org/knowledgebase/topics/125589-developer-information
3. World Bank. Indicators API v2. https://api.worldbank.org/v2/
4. World Bank. PM2.5 air pollution, mean annual exposure, indicator EN.ATM.PM25.MC.M3. https://databank.worldbank.org/metadataglossary/world-development-indicators/series/EN.ATM.PM25.MC.M3
5. Global Burden of Disease Collaborative Network. Global Burden of Disease Study 2023 (GBD 2023) Air Pollution Exposure Estimates and Risk Curves 1990–2023. IHME, 2026. DOI: https://doi.org/10.6069/K4TW-Q814. https://ghdx.healthdata.org/record/ihme-data/gbd-2023-air-pollution-exposure-estimates-1990-2023

**Document status:** Retained-file provenance, WDI indicator metadata, data-quality checks and computational execution have been audited. The local download date and historical WDI revision remain unresolved.


# Indicator metadata

# Indicator Metadata and Definitions

## 1. Purpose

This document records the definitions, measurement units, data sources and methodological considerations for the indicators used in the 2019 cross-country analysis of ambient PM2.5 exposure and life expectancy.

The indicators were obtained from the World Bank's World Development Indicators (WDI) database.

The purpose of this documentation is to establish what each variable measures and identify potential measurement limitations before interpreting the statistical results.

## 2. Summary of Indicators

| Variable | Indicator code | Measurement unit | Role in analysis |
|---|---|---|---|
| Ambient PM2.5 exposure | EN.ATM.PM25.MC.M3 | µg/m³ | Main explanatory variable |
| Life expectancy at birth | SP.DYN.LE00.IN | Years | Dependent variable |
| GDP per capita | NY.GDP.PCAP.CD | Current US$ | Economic adjustment variable |
| Current health expenditure | SH.XPD.CHEX.GD.ZS | % of GDP | Health-system adjustment variable |
| Secondary school enrolment | SE.SEC.ENRR | % gross | Additional socioeconomic indicator |
| Urban population | SP.URB.TOTL.IN.ZS | % of population | Urbanisation adjustment variable |

Study reference year: 2019.

## 3. Main Explanatory Variable: PM2.5 Exposure

**Indicator name:** PM2.5 air pollution, mean annual exposure

**Indicator code:** EN.ATM.PM25.MC.M3

**Unit:** Micrograms per cubic metre (µg/m³).

### Definition

This indicator measures population-weighted exposure to ambient fine particulate matter with an aerodynamic diameter of less than 2.5 micrometres.

PM2.5 particles are sufficiently small to penetrate deeply into the respiratory tract.

The indicator represents the average exposure of a country's population to ambient PM2.5 concentrations, accounting for population distribution in urban and rural areas.

### Data source and estimation methodology

The current World Bank metadata identifies the Global Burden of Disease Study 2023 (GBD 2023) as the source of the PM2.5 exposure estimates.

The estimation methodology combines:

- Satellite-based aerosol optical depth measurements.
- Chemical transport models.
- Available ground-level air-quality monitoring observations.
- Geophysical-statistical modelling.
- Population distribution data.

These sources are combined to produce geographically consistent estimates, including locations without direct air-quality monitoring.

Population-weighted exposure is calculated using the spatial distribution of people in urban and rural areas.

The retained WDI bulk export identifies a database `Last Updated Date` of 2026-12-16. The cited GBD 2023 source record covers 1990–2023 and records an IHME publication date of 2026-01-23 (DOI: `10.6069/K4TW-Q814`). These are database/source-vintage dates, not the 2019 observation year or a verified local download date.

### Relevance to this research

PM2.5 is the primary explanatory variable because the research investigates whether countries with higher average ambient particulate exposure tend to have different levels of life expectancy.

### Measurement limitations

The indicator is a modelled population-exposure estimate rather than a direct measurement of every individual's personal exposure.

Differences in monitoring coverage, satellite observations, model assumptions and population distribution estimates may affect comparisons between countries.

The current metadata identifies GBD 2023 estimates covering 1990–2023. Historical estimates may therefore reflect updated modelling and revisions.

**Official metadata:**  
https://databank.worldbank.org/metadataglossary/world-development-indicators/series/EN.ATM.PM25.MC.M3

## 4. Dependent Variable: Life Expectancy

**Indicator name:** Life expectancy at birth, total

**Indicator code:** SP.DYN.LE00.IN

**Unit:** Years.

### Definition

Life expectancy at birth indicates the number of years a newborn infant would live if prevailing patterns of mortality at the time of birth remained unchanged throughout the infant's life.

The indicator is a summary measure of mortality conditions in a population.

### Data source and estimation methodology

The World Bank metadata identifies the following sources:

- United Nations Population Division.
- National statistical offices.
- Eurostat demographic statistics.

Life expectancy is derived from life tables and sex- and age-specific mortality rates, or from male and female life expectancy estimates.

### Relevance to this research

Life expectancy is the dependent variable used to examine whether country-level differences in ambient PM2.5 exposure are associated with differences in population longevity.

### Measurement limitations

Life expectancy is a population-level statistical estimate, not a prediction of the actual lifespan of a particular individual.

The availability and quality of mortality statistics may differ across countries.

Annual estimates may also be affected by revisions to population and mortality estimates.

**Official metadata:**  
https://databank.worldbank.org/metadataglossary/world-development-indicators/series/SP.DYN.LE00.IN

## 5. Economic Adjustment Variable: GDP per Capita

**Indicator name:** GDP per capita (current US$)

**Indicator code:** NY.GDP.PCAP.CD

**Unit:** Current US dollars per person.

### Definition

GDP per capita is gross domestic product divided by the country's total population.

GDP represents the value of goods and services produced within an economic territory during an accounting period.

### Data source

The World Bank identifies sources including:

- National statistical organisations.
- Central banks.
- Organisation for Economic Co-operation and Development (OECD) national accounts.
- World Bank staff estimates.

### Transformation used in the analysis

GDP per capita was transformed using the natural logarithm:

log_gdp = ln(GDP per capita)

This transformation was used in the regression models to represent differences in economic development on a logarithmic scale.

### Relevance to this research

Economic development may be associated with both pollution exposure and life expectancy.

GDP per capita was therefore included as an adjustment variable to examine whether the PM2.5 association remains after accounting for differences in economic conditions.

### Measurement limitations

GDP per capita does not directly measure household income, income distribution, individual living standards or access to healthcare.

The indicator is expressed in current US dollars and is not adjusted for inflation or purchasing-power differences.

**Official metadata:**  
https://databank.worldbank.org/metadataglossary/world-development-indicators/series/NY.GDP.PCAP.CD

## 6. Health-System Adjustment Variable: Current Health Expenditure

**Indicator name:** Current health expenditure (% of GDP)

**Indicator code:** SH.XPD.CHEX.GD.ZS

**Unit:** Percentage of GDP.

### Definition

This indicator measures current health expenditure as a percentage of gross domestic product.

Current health expenditure includes healthcare goods and services consumed during a particular year.

It does not include capital expenditure such as buildings, machinery, information technology infrastructure and vaccine stocks.

### Data source and methodology

The current World Bank metadata identifies the World Health Organization's Global Health Expenditure Database as the source.

The estimates use the System of Health Accounts 2011 (SHA 2011) framework.

This framework tracks health expenditure across financing and management arrangements.

### Relevance to this research

Health expenditure provides an additional country-level indicator of healthcare resources.

It was included to investigate whether the observed relationship between PM2.5 and life expectancy changes after accounting for differences in health expenditure.

### Measurement limitations

Health expenditure as a percentage of GDP does not directly measure healthcare quality, efficiency, accessibility or health outcomes.

A higher expenditure percentage does not necessarily indicate better healthcare services.

**Official metadata:**  
https://databank.worldbank.org/metadataglossary/world-development-indicators/series/SH.XPD.CHEX.GD.ZS

## 7. Additional Socioeconomic Indicator: Secondary School Enrolment

**Indicator name:** School enrolment, secondary (% gross)

**Indicator code:** SE.SEC.ENRR

**Unit:** Gross enrolment ratio (%).

### Definition

The gross secondary school enrolment ratio is calculated by dividing the total number of students enrolled in secondary education, regardless of age, by the population of the age group officially corresponding to secondary education, multiplied by 100.

### Data source

The World Bank metadata identifies the UNESCO Institute for Statistics (UIS) as the source.

The data are obtained through the UNESCO Institute for Statistics API.

### Relevance to this research

Education is an important socioeconomic factor that may be associated with health outcomes and country development.

Secondary school enrolment was considered as an additional indicator for possible further analysis.

### Reason for exclusion from the main regression models

Only 138 of the original 200 research observations had available secondary school enrolment data.

Including this indicator would substantially reduce the sample size.

It was therefore excluded from the principal regression models to preserve a larger and more consistent analysis sample.

### Measurement limitations

Gross enrolment ratios include students regardless of age.

Consequently, the ratio may exceed 100%.

Enrolment does not necessarily represent actual attendance, educational quality or school completion.

**Official metadata:**  
https://databank.worldbank.org/metadataglossary/world-development-indicators/series/SE.SEC.ENRR

## 8. Urbanisation Adjustment Variable: Urban Population

**Indicator name:** Urban population (% of total population)

**Indicator code:** SP.URB.TOTL.IN.ZS

**Unit:** Percentage of total population.

### Definition

This indicator measures the percentage of a country's population living in urban areas.

Urban areas are defined according to the national definitions used by individual countries.

### Data source and methodology

The World Bank metadata identifies the United Nations Population Division's World Urbanization Prospects as the source.

The estimates use national definitions of urban areas and are collected and smoothed by the United Nations Population Division.

### Relevance to this research

Urbanisation may be associated with differences in air pollution exposure, population density, economic activity and healthcare access.

It was included as an adjustment variable in the extended regression model.

### Measurement limitations

Definitions of urban areas can differ between countries.

Therefore, the percentage of urban population may not represent exactly comparable settlement characteristics across all countries.

**Official metadata:**  
https://databank.worldbank.org/metadataglossary/world-development-indicators/series/SP.URB.TOTL.IN.ZS

## 9. Variable Selection and Regression Model Structure

The analysis uses three regression specifications.

### Model 1: Unadjusted model

Dependent variable:

- Life expectancy at birth.

Explanatory variable:

- PM2.5 exposure.

Purpose:

To examine the unadjusted association between ambient PM2.5 exposure and life expectancy.

### Model 2: Economic adjustment

Dependent variable:

- Life expectancy at birth.

Explanatory variables:

- PM2.5 exposure.
- Log GDP per capita.

Purpose:

To examine whether the PM2.5 association changes after accounting for economic development.

### Model 3: Extended adjustment

Dependent variable:

- Life expectancy at birth.

Explanatory variables:

- PM2.5 exposure.
- Log GDP per capita.
- Current health expenditure.
- Urban population.

Purpose:

To examine the PM2.5 association after additional adjustment for country-level healthcare expenditure and urbanisation.

All three models were refitted using the same 189 complete observations to make their results comparable.

Secondary school enrolment was not included in these principal models because of its lower data coverage.

## 10. Important Interpretation Considerations

The indicators measure different dimensions of country-level conditions.

PM2.5 represents estimated population-weighted ambient pollution exposure.

Life expectancy represents population-level mortality conditions.

GDP per capita represents average economic output per person.

Health expenditure represents current healthcare spending relative to GDP.

Secondary enrolment represents educational participation relative to the official secondary-school-age population.

Urban population represents the proportion of the population living in nationally defined urban areas.

These indicators should not be interpreted as direct measurements of individual exposure, individual health, personal income, healthcare quality, educational achievement or urban living conditions.

The study is observational and cross-sectional. Statistical associations cannot establish causation.

## 11. Metadata Verification Status

| Indicator | Definition checked | Source identified | Methodology documented |
|---|---|---|---|
| PM2.5 exposure | Yes | GBD 2023 / IHME | Yes |
| Life expectancy | Yes | UN Population Division and national sources | Yes |
| GDP per capita | Yes | National accounts and World Bank sources | Yes |
| Current health expenditure | Yes | WHO | Yes |
| Secondary enrolment | Yes | UNESCO UIS | Yes |
| Urban population | Yes | UN Population Division | Yes |

The definitions above reflect the current World Bank metadata consulted during documentation. They do not independently prove that the exact historical source files previously downloaded by the researcher used the same metadata version.

The original downloaded files and their retrieval dates must be retained for reproducibility.

## 12. References

1. World Bank. PM2.5 air pollution, mean annual exposure. Indicator EN.ATM.PM25.MC.M3.  
   https://databank.worldbank.org/metadataglossary/world-development-indicators/series/EN.ATM.PM25.MC.M3

2. World Bank. Life expectancy at birth, total (years). Indicator SP.DYN.LE00.IN.  
   https://databank.worldbank.org/metadataglossary/world-development-indicators/series/SP.DYN.LE00.IN

3. World Bank. GDP per capita (current US$). Indicator NY.GDP.PCAP.CD.  
   https://databank.worldbank.org/metadataglossary/world-development-indicators/series/NY.GDP.PCAP.CD

4. World Bank. Current health expenditure (% of GDP). Indicator SH.XPD.CHEX.GD.ZS.  
   https://databank.worldbank.org/metadataglossary/world-development-indicators/series/SH.XPD.CHEX.GD.ZS

5. World Bank. School enrolment, secondary (% gross). Indicator SE.SEC.ENRR.  
   https://databank.worldbank.org/metadataglossary/world-development-indicators/series/SE.SEC.ENRR

6. World Bank. Urban population (% of total population). Indicator SP.URB.TOTL.IN.ZS.  
   https://databank.worldbank.org/metadataglossary/world-development-indicators/series/SP.URB.TOTL.IN.ZS

7. World Bank. Indicators API documentation.  
   https://datahelpdesk.worldbank.org/knowledgebase/topics/125589-developer-information

---

**Document status:** Current indicator definitions and metadata reviewed. Historical data-version verification and final source-file provenance remain outstanding.

# Reproducibility

# Research Reproducibility Record

**Project:** Country-level PM2.5 exposure and life expectancy, 2019  
**Author:** Sai Siddharth Kumar Chitrala  
**Project directory:** `D:\Projects\AirPollutionResearch`

## 1. Computing environment

| Component | Version / configuration |
|---|---|
| Operating system | Windows, 64-bit |
| Python | 3.15.3 |
| pip | 26.3.1 |
| pandas | 3.1.2 |
| NumPy | 2.5.5 |
| SciPy | 1.18.1 |
| statsmodels | 0.15.0 |
| matplotlib | 3.11.2 |
| scikit-learn | 1.10.0 |
| seaborn | 0.13.2 |
| tabulate | 0.10.0 |

The project uses a local Python virtual environment at `.venv`. The Python executable and pip installation were verified to resolve to this environment.

The complete package list is recorded in the project-root `requirements.txt` file.

## 2. Data sources

The study uses World Bank World Development Indicators (WDI) data for 2019.

| Variable | Indicator code |
|---|---|
| PM2.5 exposure | EN.ATM.PM25.MC.M3 |
| Life expectancy at birth | SP.DYN.LE00.IN |
| GDP per capita | NY.GDP.PCAP.CD |
| Health expenditure (% GDP) | SH.XPD.CHEX.GD.ZS |
| Secondary school enrolment | SE.SEC.ENRR |
| Urban population (%) | SP.URB.TOTL.IN.ZS |

## 3. Dataset preparation

The core dataset contains 200 economy records. Data were merged using World Bank economy/country codes.

The independently audited combined dataset contains 200 records and eight columns. No duplicate economy codes or missing identifiers were found.

Variable coverage:
- PM2.5: 200 observations.
- Life expectancy: 200 observations.
- GDP per capita: 196 observations.
- Health expenditure: 192 observations.
- Secondary enrolment: 138 observations.
- Urban population: 200 observations.

No missing values were imputed. Complete-case analysis was used for regression models.

## 4. Statistical analysis

The study uses:
- Pearson correlation.
- Spearman rank correlation.
- Ordinary least squares regression.
- HC3 heteroscedasticity-robust standard errors.
- 95% confidence intervals.
- Breusch–Pagan heteroscedasticity test.
- Ramsey RESET specification test.
- Variance inflation factors.
- Cook's distance and leverage diagnostics.
- Influence sensitivity analyses.

The three regression models were evaluated on a common complete-case sample of 189 observations.

## 5. Verified diagnostic findings

The extended model's VIF values were:

| Predictor | VIF |
|---|---:|
| PM2.5 | 1.380 |
| Log GDP per capita | 2.266 |
| Health expenditure | 1.268 |
| Urban population | 2.076 |

The results do not indicate severe multicollinearity under a VIF threshold of 5.

The Breusch–Pagan test returned p = 0.085, and the Ramsey RESET test returned p = 0.514.

Influence diagnostics identified several observations for sensitivity analysis. These observations were not automatically removed from the primary model.

## 6. Reproducibility files

Important project files include:

- `requirements.txt`
- `manuscript/data_provenance.md`
- `manuscript/indicator_metadata.md`
- `manuscript/independent_data_quality_audit.md`
- `manuscript/multicollinearity_diagnostics.md`
- `manuscript/statistical_results_record.md`
- `src/independent_data_quality_audit.py`
- `src/independent_model_replication.py`
- `src/extended_model_diagnostics.py`
- `src/final_model_validation.py`

Key outputs are stored in `results/` and `figures/`.

## 7. Interpretation and limitations

This is an observational, cross-sectional ecological study. The results describe associations between economy-level indicators and must not be interpreted as evidence of causation or individual-level relationships.

Missing covariate data reduce the regression sample. Results may also be sensitive to influential observations, model specification, and the selected data vintage.

## 8. Verified execution and remaining provenance limits

The updated local master pipeline is `src/run_research_pipeline.py`. It rebuilds the two processed datasets from retained local files, inventories raw inputs, audits data and metadata, checks dataset consistency, generates descriptive/correlation and sensitivity outputs, independently fits the three common-sample regressions, writes model diagnostics, and regenerates figures and tables. It does not download or overwrite raw sources. The pipeline was run successfully before and after the audit changes using the project `.venv` interpreter.

The pre-audit file manifest is `results/pre_audit_sha256.csv`; it records the original 97 tracked files and their baseline Git commit. The source-specific manifest is `results/source_file_inventory.txt`. The processed core and GDP datasets rebuilt byte-identically to their pre-audit versions, and raw files remained unchanged during the rebuild.

The installed analysis package versions are recorded above and pinned in `requirements.txt`; pip's dry-run parser check succeeded. That file is a 117-package environment snapshot, not a minimal direct-dependency specification. A clean-environment installation and independent reproduction were not run.

Still unresolved: the exact local download/request date for the retained files, the historical WDI revision identifier, and the original JSON/API responses are not recorded. Accordingly, the analysis is reproducible from retained files, but the remote data-acquisition event and exact historic data vintage are not independently reproducible. No stochastic step is used, so no random seed is required.

# Final independent verification

# Final Independent Project Verification Report

> **Historical report:** This document records the 2026-12-25 verification and is not current status. Since this verification, superseded files were moved to `legacy/`, Central African Republic sensitivity was added to the results and limitations, 189-record plots and labels were updated, the UK label was repositioned, the deliverables bibliography and figure paths were fixed, and these current documentation/testing changes were made.

**Project:** Association Between Ambient PM2.5 Air Pollution and Life Expectancy Across Countries and Economies in 2019  
**Verification date:** 2026-12-25  
**Project root:** `D:\Projects\AirPollutionResearch`  
**Verified interpreter:** `D:\Projects\AirPollutionResearch\.venv\Scripts\python.exe` (Python 3.15.3)

## 1. Project overview

The independent verification reconstructed the data from retained raw World Bank exports, recalculated the descriptive, correlation and regression results, ran the 16-stage master pipeline twice plus an additional repeatability run, and audited scripts, source metadata, figures/tables and manuscript drafts.

The project is computationally well supported for the stated N=200 core sample and N=189 common complete-case regression sample. It is **not unconditional publication-ready**: residual non-normality, influential observations, possible cross-economy dependence, missing covariate data, residual confounding and unresolved provenance details remain.

The phrase “countries/economies” is appropriate. The 200 records are World Bank country/economy records, not 200 verified sovereign countries.

## 2. File inventory

Current inventory: 30 Python scripts, 14 raw-data/metadata files, 2 processed datasets, 29 result files, 9 figures, 15 manuscript documents, and root `README.md`/`requirements.txt`.

- Raw datasets and metadata: present.
- Processed datasets: present and rebuildable from retained local sources.
- Analysis scripts: present.
- Statistical results: present.
- Figures: present, including 9 PNG/PDF files.
- Manuscript documents: present, but remain section drafts and audit documents rather than one complete journal-formatted manuscript.
- Required dependencies: `requirements.txt` is present. It is UTF-16 encoded and pip-readable. It is a 117-package environment snapshot rather than a minimal direct-dependency manifest.
- `pip check`: no broken requirements.
- requirements dry-run: exit 0.

## 3. Script execution audit

All 30 scripts parsed successfully with AST (0 syntax errors).

### Current 16-stage workflow

Observed successfully in the master pipeline:

1. `source_file_inventory.py`
2. `prepare_dataset.py`
3. `merge_gdp.py`
4. `data_quality_audit.py`
5. `independent_data_quality_audit.py`
6. `indicator_metadata_audit_v2.py`
7. `verify_pipeline_consistency.py`
8. `analyse_data.py`
9. `sensitivity_analysis.py`
10. `independent_model_replication.py`
11. `extended_model_diagnostics.py`
12. `final_model_validation.py`
13. `extended_influence_sensitivity.py`
14. `create_research_tables.py`
15. `create_figure1.py`
16. `create_publication_regression_table.py`

All stages completed in both timed runs and in the additional repeatability run.

### Safe scripts executed separately

- `inspect_data.py`: PASS, read-only inspection.
- `inspect_outliers.py`: PASS, read-only lists.
- `verify_source_values.py`: PASS, read-only source-value spot checks.
- `check_dataset_ranges.py`: PASS, read-only range/coverage check.
- `check_pm25_minimum.py`: PASS, read-only three-dataset check.
- `create_indicator_metadata_audit.py`: PASS; compatibility report output, not the pipeline's primary v2 audit.

### Network/download scripts not executed

- `download_gdp.py`
- `download_additional_variables.py`
- `download_indicator_metadata.py`

These can use external services and overwrite raw/metadata files. They were not run, consistent with the request not to execute uncontrolled download steps.

### Legacy, duplicate or exploratory scripts

Not treated as current production workflow:

- `extended_regression.py`
- `regression_analysis.py`
- `regression_diagnostics.py`
- `influence_sensitivity.py`
- `create_indicator_metadata_audit.py` is compatibility metadata tooling rather than the primary v2 audit.
- `extended_model_diagnostics.py`, `final_model_validation.py`, `extended_influence_sensitivity.py` and `independent_model_replication.py` are active diagnostics/production scripts.
- `check_dataset_ranges.py`, `check_pm25_minimum.py`, `inspect_data.py`, `inspect_outliers.py`, `verify_source_values.py` are read-only/verification tools.

The legacy scripts are syntactically valid, but several represent older sample/output paths and duplicate current analyses. They should be clearly labeled or moved to `legacy/` rather than silently presented as current scripts.

## 4. Data integrity results

Independent reconstruction from raw WDI and retained auxiliary files produced:

- 200 records.
- 200 unique country/economy codes.
- 0 duplicate codes.
- 0 missing country codes.
- No unmatched research records in the core/additional merges.
- No reconstructed-versus-saved dataset differences for core and GDP variables or all audited research columns.

Coverage:

| Variable | Available |
|---|---:|
| PM2.5 | 200 |
| Life expectancy | 200 |
| GDP per capita | 196 |
| Health expenditure | 192 |
| Secondary enrolment | 138 |
| Urban population | 200 |

The common extended-model sample has 189 observations and 11 excluded records. All observed GDP values in the 189-case sample are positive.

Verified ranges:

| Variable | Minimum | Economy | Maximum | Economy |
|---|---:|---|---:|---|
| PM2.5 (µg/m³) | 1.846401105 | Greenland | 99.858534096 | Qatar |
| Life expectancy (years) | 31.530 | Central African Republic | 86.151 | Monaco |
| GDP per capita (US$) | 234.310616 | Burundi | 197,142.548551 | Monaco |
| Health expenditure (% GDP) | 2.12712646 | Bangladesh | 22.22294044 | Tuvalu |
| Secondary enrolment (%) | 20.19288 | Chad | 156.63538 | Belgium |
| Urban population (%) | 13.927826745 | Papua New Guinea | 100.000 | Bahrain |

India and the United Kingdom match both saved datasets and retained source values:

- India: PM2.5 53.598149, life expectancy 70.746, GDP per capita 2041.428637, health expenditure 2.952998, urban population 33.813958.
- United Kingdom: PM2.5 10.289071, life expectancy 81.369122, GDP per capita 43361.299804, health expenditure 9.979541, urban population 82.669942.

No differences were found in the reconstructed versus saved core, GDP or independently audited datasets.

## 5. Source provenance results

Verified indicator codes:

- PM2.5: `EN.ATM.PM25.MC.M3`, µg/m³.
- Life expectancy: `SP.DYN.LE00.IN`, years.
- GDP per capita: `NY.GDP.PCAP.CD`, current US$ per person.
- Health expenditure: `SH.XPD.CHEX.GD.ZS`, % of GDP.
- Secondary enrolment: `SE.SEC.ENRR`, gross enrolment ratio (%).
- Urban population: `SP.URB.TOTL.IN.ZS`, % of total population.

The World Bank API `unit` property is blank for the checked records, while retained metadata/names and WDI metadata establish the units above. PM2.5 is population-weighted ambient exposure. Life expectancy is a period-life-expectancy indicator.

The retained PM2.5 and life-expectancy WDI exports record `Last Updated Date = 2026-12-16`. This is not a proven local download date and is not the 2019 observation year. The PM2.5 metadata cites GBD 2023/IHME. The IHME GHDx record covers 1990–2023 and lists publication date 2026-01-23. Its `date accessed` metadata is not the project download date.

SHA-256 checksums are recorded for raw files in `results/source_file_inventory.txt`. The pre-audit manifest records hashes for the original 97 files. The exact local download/request date and historical WDI revision identifier are not independently available.

## 6. Statistical replication results

All three models use N=189 and HC3 robust standard errors.

| Model | PM2.5 coefficient | HC3 SE | p | 95% CI | R² | adjusted R² | AIC |
|---|---:|---:|---:|---:|---:|---:|---:|
| PM2.5 only | -0.139764 | 0.064538 | 0.030341 | [-0.266256, -0.013272] | 0.064810 | 0.059809 | 1314.404 |
| PM2.5 + log GDP | 0.020099 | 0.023499 | 0.392393 | [-0.025959, 0.066157] | 0.675037 | 0.671543 | 1116.623 |
| Extended | 0.009266 | 0.027197 | 0.733314 | [-0.044038, 0.062571] | 0.677418 | 0.670405 | 1119.234 |

The independent recalculation agrees with the established values.

- Full N=200 Pearson r=-0.274919, p=8.16×10⁻⁵.
- Full N=200 Spearman rho=-0.376863, p=3.79×10⁻⁸.
- Common N=189 Pearson r=-0.254578, p=0.000408.
- Common N=189 Spearman rho=-0.357655, p=4.36×10⁻⁷.

The model hierarchy is scientifically justifiable as unadjusted, economic adjustment and extended covariate adjustment, but it was not independently demonstrated that GDP/health/urban variables are appropriately causal or pre-exposure confounders. Results should not be model-selected solely from PM2.5 p-values or R².

## 7. Diagnostic verification

- VIF: PM2.5 1.380; log GDP 2.2658; health expenditure 1.2682; urban 2.0764.
- Breusch–Pagan LM p=0.0850 (F p=0.0848); not proof of homoscedasticity.
- Ramsey RESET p=0.5135; not proof of correct functional form.
- Quadratic PM2.5 term: coefficient -0.001513, HC3 SE 0.001710, p=0.3763.
- Jarque–Bera statistic 940.32, p≈6.49×10⁻²⁰⁵; strong residual non-normality.
- Cook's threshold 4/n=0.021164 flags 8 observations.
- Leverage threshold 2k/n=0.052910 flags 15 observations.
- Durbin–Watson 1.9139 is recorded but not meaningfully interpreted for a cross-section.

Influence sensitivity:

| Sample | PM2.5 coefficient | HC3 SE | p |
|---|---:|---:|---:|
| All 189 | 0.009266 | 0.027197 | 0.733314 |
| Exclude CAF | 0.016276 | 0.026785 | 0.543421 |
| Exclude LSO | 0.017172 | 0.026842 | 0.522339 |
| Exclude NGA | 0.024226 | 0.024668 | 0.326060 |
| Exclude 8 Cook-flagged | 0.039845 | 0.019994 | 0.046273 |

The Cook-flagged result is sensitive and borderline significant, but not a reason to replace or select the full-sample primary model.

## 8. Figure and table verification

Figure 1 PNG/PDF, residual diagnostics and source figure files exist and are non-empty. The publication table's PM2.5 coefficients and CIs match `independent_model_replication.csv`. The Figure 1 caption N=189 and Pearson r=-0.255 are consistent with the common complete-case scatter. PNGs are 300 dpi. PDF Figure 1 is valid. One prior exact repeatability check found some figure/PDF metadata variants; seed and PDF creation-date metadata corrections address random confidence-band and timestamp behavior, but not all byte-for-byte reproducibility across every generated artifact.

## 9. Manuscript consistency

The manuscripts describe the study as cross-sectional, ecological/country/economy-level and observational. Causal language is generally avoided, ecological fallacy and missingness/residual confounding are acknowledged, and influential observations are discussed.

Targeted corruption-token search found no `Â`, `â€“`, replacement-character or malformed directory-tree matches in the manuscript Markdown. The project audit draft remains a collection of reports/drafts rather than a complete journal manuscript.

Areas requiring manuscript/editorial cleanup:

- Ensure no draft still claims diagnostic tests “prove” assumptions.
- Preserve a clear distinction among full-sample descriptive N=200, GDP N=196 and common regression N=189.
- Secondary enrolment: 138/200 in the research sample; an additional-model complete case with all required covariates is 136.
- Refer to World Bank “country/economy records,” not sovereign countries.
- State that HC3 addresses heteroscedasticity in covariance estimation and does not cure misspecification or non-independence.
- Cross-economy dependence/spatial structure should be acknowledged or tested.

## 10. Reproducibility assessment

The two final timed pipeline runs both exited 0 and completed all 16 stages. The additional repeatability run also exited 0 and completed all stages.

In the two timed runs, 31 of 33 mirrored expected outputs were byte-identical and two timestamped audit outputs varied. In the additional consecutive hash check, 29 of 33 mirrored outputs were byte-identical and four differed: source inventory, compatibility metadata audit CSV/report and independent audit report. The differing source is time stamps or timestamp-sensitive audit/metadata serialization; numerical/statistical outputs and core figures should be compared separately. This project should not be described as fully byte-reproducible.

Computational reproduction from retained files is supported. Exact remote acquisition, original API JSON responses and the historical WDI revision are not reproducible from retained provenance.

## 11. Prompt 1 and Prompt 2 scope check

Prompt 1’s combined [project_audit_report.md](project_audit_report.md) covers most requested delivery categories: inventory, script/data/source/statistical/reproducibility/manuscript audits, corrections, limitations, execution, final structure and readiness. It is not a substitute for the separate final report requested in Prompt 2.

Prompt 2 requested an independent, final report covering script-by-script execution, independent reconstruction, source metadata, manuscript and pipeline repeatability. This report fulfills that scope at a summary level. Exact script-level “exec/expected-output/source-modification/obsolete” outcomes are summarized in section 3 rather than a 30-row table.

## 12. Errors corrected

Verified corrections/deliverables include:

- Corrected metadata parser/report generation for PM2.5/life-expectancy bulk export fields.
- Recomputed coverage instead of hard-coded carried-forward values.
- Separated full-sample from complete-case ranges.
- Added GDP positivity validation.
- Added confidence intervals and source-scale notes to publication table.
- Added Jarque–Bera, quadratic PM2.5 sensitivity and joint HC3 adjustment tests.
- Seeded scatter-bootstrap behavior and removed PDF run-time creation-date metadata.
- Expanded and verified master pipeline.
- Added root README and pre-audit hash manifest.
- Added this final report.

## 13. Outstanding issues

1. Exact local download/request date and original API response bodies are missing.
2. Historical WDI revision identifier/database revision is missing.
3. Residuals are strongly non-normal.
4. N=189 estimate is sensitive to influence exclusions.
5. Spatial/regional/cross-economy dependence is not modeled.
6. Complete-case missingness may be systematic.
7. Secondary enrolment is not included in the primary model hierarchy because of coverage.
8. “Requirements.txt” is an environment snapshot rather than a minimal reproducible direct-dependency manifest.
9. Legacy scripts and historical N=196 outputs may be mistaken for current outputs.
10. Manuscripts are section drafts, not a complete journal manuscript.
11. Byte-for-byte repeatability is limited by timestamps/metadata and possibly other serialization; numerical repeatability is stronger.

## 14. Final recommendations

- Add a machine-readable provenance file containing download/request date, URL/parameters, database revision if available, source response hashes and data-vintage statement.
- Mark or move legacy scripts and N=196 outputs under `legacy/`.
- Use a minimal direct-dependency file (or clearly distinguish full environment snapshot from direct requirements).
- Add a final complete manuscript plus reference/formatting pass.
- Consider robust/resampling or multilevel/spatial specifications and report whether conclusions are stable.
- Pre-register or justify model hierarchy scientifically; do not select primary model on p-value or AIC.
- Report missingness and potentially informative missingness explicitly.
- Add data-quality and model tests to an automated test suite.
- Normalize timestamped reports or write run metadata separately if byte repeatability is an objective.

## 15. Final assessment

| Area | Assessment |
|---|---|
| Data integrity | **Verified and complete** for retained files and 200/189 samples; no reconstructed-versus-saved differences found. |
| Statistical reliability | **Verified but limited**: principal results reproduce; residual non-normality and influence sensitivity limit confidence. |
| Research methodology | **Verified but limited**: observational ecological design is clear, but covariate causality, missingness and dependence need deeper treatment. |
| Code quality | **Generally adequate**: pipeline works and scripts parse; legacy duplication and broad requirements are weaknesses. |
| Reproducibility | **Verified for local retained files, limited byte repeatability**: numerical outputs reproduce, timestamps/metadata vary. |
| Manuscript quality | **Substantially developed drafts, not submission-complete**. |
| Publication readiness | **Not unconditional**: promising/audited, but residual and influence issues, provenance gaps and incomplete manuscript integration remain. |

**Exact remaining actions:** provenance acquisition/date/revision, legacy cleanup, minimal dependencies, stronger missingness/dependence/influence analysis, and completion of a journal-formatted manuscript.
