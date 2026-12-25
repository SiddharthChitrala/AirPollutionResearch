# Indicator Metadata Audit

Audit date: 2026-12-25

Original sample size: 200

## Indicator inventory

### PM2.5 exposure

- Indicator code: `EN.ATM.PM25.MC.M3`
- Indicator name: PM2.5 air pollution, mean annual exposure (micrograms per cubic meter)
- Unit: µg/m³
- World Bank source: World Development Indicators
- Source organisation: Global Burden of Disease Study 2023 (GBD 2023) Air Pollution Exposure Estimates and Risk Curves 1990-2023, GBD Collaborator Network, uri: https://ghdx.healthdata.org/record/ihme-data/gbd-2023-air-pollution-exposure-estimates-1990-2023, note: Need to create account to retrieve data., publisher: Institute for Health Metrics and Evaluation (IHME), date accessed: 2026-04-03, date published: 2026-01-23
- Available observations: 200
- Missing observations: 0
- Metadata file: `data\raw\API_EN.ATM.PM25.MC.M3_DS2_en_csv_v2_12701\Metadata_Indicator_API_EN.ATM.PM25.MC.M3_DS2_en_csv_v2_12701.csv`

**Definition:** Population-weighted exposure to ambient PM2.5 pollution is defined as the average level of exposure of a nation's population to concentrations of suspended particles measuring less than 2.5 microns in aerodynamic diameter, which are capable of penetrating deep into the respiratory tract and causing severe health damage. Exposure is calculated by weighting mean annual concentrations of PM2.5 by population in both urban and rural areas.

### Life expectancy

- Indicator code: `SP.DYN.LE00.IN`
- Indicator name: Life expectancy at birth, total (years)
- Unit: years
- World Bank source: World Development Indicators
- Source organisation: World Population Prospects, United Nations (UN), uri: UN Population Division;
Statistical databases and publications from national statistical offices, National Statistical Offices (NSOs), note: Derived from male and female life expectancy at birth from sources such as statistical databases and publications from national statistical offices.;
Demographic Statistics, Eurostat (ESTAT), note: Derived from male and female life expectancy at birth from sources such as Eurostat: Demographic Statistics.
- Available observations: 200
- Missing observations: 0
- Metadata file: `data\raw\API_SP.DYN.LE00.IN_DS2_en_csv_v2_372\Metadata_Indicator_API_SP.DYN.LE00.IN_DS2_en_csv_v2_372.csv`

**Definition:** Life expectancy at birth indicates the number of years a newborn infant would live if prevailing patterns of mortality at the time of its birth were to stay the same throughout its life.

### GDP per capita

- Indicator code: `NY.GDP.PCAP.CD`
- Indicator name: GDP per capita (current US$)
- Unit: current US$ per person
- World Bank source: World Development Indicators
- Source organisation: Country official statistics, National Statistical Organizations and/or Central Banks;
National Accounts data files, Organisation for Economic Co-operation and Development (OECD);
Staff estimates, World Bank (WB)
- Available observations: 196
- Missing observations: 4
- Metadata file: `data\raw\metadata_gdp_per_capita.csv`

**Definition:** Gross domestic product is the total income earned through the production of goods and services in an economic territory during an accounting period. It can be measured in three different ways: using either the expenditure approach, the income approach, or the production approach. The core indicator has been divided by the general population to achieve a per capita estimate.This indicator is expressed in current prices, meaning no adjustment has been made to account for price changes over time. This indicator is expressed in United States dollars.

### Health expenditure

- Indicator code: `SH.XPD.CHEX.GD.ZS`
- Indicator name: Current health expenditure (% of GDP)
- Unit: % of GDP
- World Bank source: World Development Indicators
- Source organisation: Global Health Expenditure Database, updated December 12th, 2025, World Health Organization (WHO), uri: https://apps.who.int/nha/database
- Available observations: 192
- Missing observations: 8
- Metadata file: `data\raw\metadata_health_expenditure.csv`

**Definition:** Level of current health expenditure expressed as a percentage of GDP.  Estimates of current health expenditures include healthcare goods and services consumed during each year. This indicator does not include capital health expenditures such as buildings, machinery, IT and stocks of vaccines for emergency or outbreaks.

### Secondary enrolment

- Indicator code: `SE.SEC.ENRR`
- Indicator name: School enrollment, secondary (% gross)
- Unit: gross enrolment ratio (%)
- World Bank source: World Development Indicators
- Source organisation: Data API, UN Educational, Scientific and Cultural Organization (UNESCO), uri: https://databrowser.uis.unesco.org/resources, note: The data are obtained through the UIS API.  Detailed documentation is available at: https://api.uis.unesco.org/api/public/documentation/, publisher: UNESCO Institute for Statistics (UIS), type: Bulk file (csv), date accessed: 2026-11-19, date published: 2026-11
- Available observations: 138
- Missing observations: 62
- Metadata file: `data\raw\metadata_secondary_enrolment.csv`

**Definition:** Gross enrollment ratio is the ratio of total enrollment, regardless of age, to the population of the age group that officially corresponds to the level of education shown. Secondary education completes the provision of basic education that began at the primary level, and aims at laying the foundations for lifelong learning and human development, by offering more subject- or skill-oriented instruction using more specialized teachers.

### Urban population

- Indicator code: `SP.URB.TOTL.IN.ZS`
- Indicator name: Urban population (% of total population)
- Unit: % of total population
- World Bank source: World Development Indicators
- Source organisation: World Urbanization Prospects, United Nations (UN), uri: https://population.un.org/wup/, note: United Nations Population Division's World Urbanization Prospects, National definitions, publisher: UN Population Division
- Available observations: 200
- Missing observations: 0
- Metadata file: `data\raw\metadata_urban_population.csv`

**Definition:** Urban population refers to people living in urban areas as defined by national statistical offices. The data are collected and smoothed by United Nations Population Division.

## Data coverage summary

| Variable | Available | Missing | Total |
|---|---:|---:|---:|
| PM2.5 exposure | 200 | 0 | 200 |
| Life expectancy | 200 | 0 | 200 |
| GDP per capita | 196 | 4 | 200 |
| Health expenditure | 192 | 8 | 200 |
| Secondary enrolment | 138 | 62 | 200 |
| Urban population | 200 | 0 | 200 |

## Methodological notes

All six indicators are distributed through the World Bank World Development Indicators database. Their underlying source organisations differ.

The metadata describe indicator definitions and reported sources. They do not independently establish the accuracy of individual country observations.

Coverage was recalculated from the 200-record processed research dataset joined to the retained additional-variable file by country_code.

The World Bank export's Last Updated Date is not the local download date. The underlying PM2.5 source metadata describes GBD 2023 estimates; reference year 2019 is distinct from the estimate vintage and publication dates.

Official metadata cross-checks: World Bank WDI indicator pages and the IHME GHDx GBD 2023 air-pollution record.

- https://databank.worldbank.org/metadataglossary/world-development-indicators/series/EN.ATM.PM25.MC.M3
- https://ghdx.healthdata.org/record/ihme-data/gbd-2023-air-pollution-exposure-estimates-1990-2023
