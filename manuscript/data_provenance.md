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

## 3. API Retrieval Method

Data were retrieved programmatically using the World Bank Indicators API, version 2.

The API supports:

- Year-specific data retrieval using the `date` parameter.
- JSON responses using the `format=json` parameter.
- Pagination using the `page` and `per_page` parameters.
- Retrieval of multiple indicators through indicator codes.

An example API request for life expectancy in 2019 is:

`https://api.worldbank.org/v2/country/all/indicator/SP.DYN.LE00.IN?date=2019&format=json&per_page=2000`

The API documentation describes these query parameters and retrieval methods.

**Important reproducibility note:** The exact retrieval date, original API responses, and database revision identifiers should be recorded separately where available. The API documentation establishes the retrieval method, not the historical version of the underlying estimates.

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

The datasets were merged while retaining the original 200 research observations.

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

The research project uses the following directory structure:

```text
AirPollutionResearch/
â”‚
â”œâ”€â”€ data/
â”‚   â”œâ”€â”€ raw/
â”‚   â”‚   â”œâ”€â”€ World Bank original downloads
â”‚   â”‚   â”œâ”€â”€ gdp_per_capita_worldbank_2019.csv
â”‚   â”‚   â””â”€â”€ additional_variables_2019.csv
â”‚   â”‚
â”‚   â””â”€â”€ processed/
â”‚       â”œâ”€â”€ air_pollution_life_expectancy_2019.csv
â”‚       â””â”€â”€ air_pollution_life_expectancy_gdp_2019.csv
â”‚
â”œâ”€â”€ figures/
â”‚   â”œâ”€â”€ figure1_pm25_life_expectancy.png
â”‚   â””â”€â”€ figure1_pm25_life_expectancy.pdf
â”‚
â”œâ”€â”€ results/
â”‚   â”œâ”€â”€ table1_descriptive_statistics.csv
â”‚   â”œâ”€â”€ table2_correlations.csv
â”‚   â”œâ”€â”€ table3_regression_results.csv
â”‚   â”œâ”€â”€ table3_model_summary.csv
â”‚   â”œâ”€â”€ table4_influence_sensitivity.csv
â”‚   â””â”€â”€ data_quality_audit.txt
â”‚
â”œâ”€â”€ src/
â”‚   â”œâ”€â”€ prepare_dataset.py
â”‚   â”œâ”€â”€ regression_analysis.py
â”‚   â”œâ”€â”€ extended_regression.py
â”‚   â”œâ”€â”€ final_model_validation.py
â”‚   â”œâ”€â”€ extended_influence_sensitivity.py
â”‚   â”œâ”€â”€ create_figure1.py
â”‚   â”œâ”€â”€ create_research_tables.py
â”‚   â””â”€â”€ data_quality_audit.py
â”‚
â””â”€â”€ manuscript/
    â””â”€â”€ data_provenance.md
```
## 8.1 Verification of Original Downloaded Source Files

The original downloaded World Bank CSV files were inspected to verify their metadata and source information.

### World Bank download metadata

The downloaded PM2.5 and life expectancy datasets identify their data source as World Development Indicators.

Both datasets contain the following metadata:

- Data source: World Development Indicators.
- Last Updated Date: 2026-12-16.
- Data structure: Country-level records with annual observations.
- File format: CSV.
- Observation period: Historical annual indicator series.

The recorded last-updated date refers to the metadata contained in the downloaded files and should not be interpreted as the researcher's download date.

### PM2.5 source verification

The downloaded indicator metadata identifies:

- Indicator code: EN.ATM.PM25.MC.M3.
- Indicator name: PM2.5 air pollution, mean annual exposure (micrograms per cubic meter).
- Underlying source: Global Burden of Disease Study 2023.
- Source publication date: 2026-01-23.
- Metadata source access date recorded in the file: 2026-04-03.
- Source organisation: Institute for Health Metrics and Evaluation (IHME).

The underlying estimates cover 1990â€“2023 and use population-weighted ambient PM2.5 exposure estimates.

### Life expectancy source verification

The downloaded indicator metadata identifies:

- Indicator code: SP.DYN.LE00.IN.
- Indicator name: Life expectancy at birth, total (years).
- Main source: World Population Prospects, United Nations.
- Additional sources: National statistical offices and Eurostat demographic statistics.

The indicator measures the expected number of years a newborn would live if the prevailing mortality patterns at birth remained unchanged throughout life.

### Source-file limitations

The current inventory confirms the existence and structure of the downloaded CSV files.

The exact download date has not yet been independently established.

The GDP and additional-variable datasets require their own indicator metadata and source verification.

SHA-256 file fingerprints are maintained in:

`results/source_file_inventory.txt`

These fingerprints can be used to identify the exact local files used in subsequent analysis.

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

Influential observations were not automatically removed from the primary analysis. The full eligible sample remains the basis for the principal results.

### 9.7 Database revisions

Historical World Bank estimates may be revised when source data, estimation methods or database versions are updated.

Consequently, the exact downloaded source files should be retained and their retrieval dates recorded.

## 10. Reproducibility Statement

The analysis was conducted using Python in a local Visual Studio Code environment.

Raw datasets, processed datasets, analysis scripts, statistical outputs, figures and audit reports are maintained separately within the project directory.

The data-quality audit provides a reproducible check of the merged research dataset and the complete-case analysis sample.

The original downloaded datasets should remain unchanged. Any subsequent corrections or updates should be documented and applied through the data-preparation scripts.

## 11. References and Documentation

1. World Bank. World Development Indicators. https://data.worldbank.org/
2. World Bank. Indicators API Documentation. https://datahelpdesk.worldbank.org/knowledgebase/topics/125589-developer-information
3. World Bank. Indicators API v2. https://api.worldbank.org/v2/

**Document status:** Data preparation and quality audit completed. Indicator metadata verification and final methodological documentation remain to be completed before manuscript submission.
