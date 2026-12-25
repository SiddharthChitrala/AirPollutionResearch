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
