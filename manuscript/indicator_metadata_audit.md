# Indicator Metadata Audit

Audit prepared: 2026-12-25

## Research indicator inventory

### PM2.5 exposure

- Indicator code: `None`
- Indicator name: None
- Source: None
- Source organisation: None
- Available observations: 200 / 200
- Metadata file: `data\raw\API_EN.ATM.PM25.MC.M3_DS2_en_csv_v2_12701\Metadata_Indicator_API_EN.ATM.PM25.MC.M3_DS2_en_csv_v2_12701.csv`

**Definition:** None

### Life expectancy

- Indicator code: `None`
- Indicator name: None
- Source: None
- Source organisation: None
- Available observations: 200 / 200
- Metadata file: `data\raw\API_SP.DYN.LE00.IN_DS2_en_csv_v2_372\Metadata_Indicator_API_SP.DYN.LE00.IN_DS2_en_csv_v2_372.csv`

**Definition:** None

### GDP per capita

- Indicator code: `NY.GDP.PCAP.CD`
- Indicator name: GDP per capita (current US$)
- Source: {'id': '2', 'value': 'World Development Indicators'}
- Source organisation: Country official statistics, National Statistical Organizations and/or Central Banks;
National Accounts data files, Organisation for Economic Co-operation and Development (OECD);
Staff estimates, World Bank (WB)
- Available observations: 196 / 200
- Metadata file: `data\raw\metadata_gdp_per_capita.csv`

**Definition:** Gross domestic product is the total income earned through the production of goods and services in an economic territory during an accounting period. It can be measured in three different ways: using either the expenditure approach, the income approach, or the production approach. The core indicator has been divided by the general population to achieve a per capita estimate.This indicator is expressed in current prices, meaning no adjustment has been made to account for price changes over time. This indicator is expressed in United States dollars.

### Health expenditure

- Indicator code: `SH.XPD.CHEX.GD.ZS`
- Indicator name: Current health expenditure (% of GDP)
- Source: {'id': '2', 'value': 'World Development Indicators'}
- Source organisation: Global Health Expenditure Database, updated December 12th, 2025, World Health Organization (WHO), uri: https://apps.who.int/nha/database
- Available observations: 192 / 200
- Metadata file: `data\raw\metadata_health_expenditure.csv`

**Definition:** Level of current health expenditure expressed as a percentage of GDP.  Estimates of current health expenditures include healthcare goods and services consumed during each year. This indicator does not include capital health expenditures such as buildings, machinery, IT and stocks of vaccines for emergency or outbreaks.

### Secondary enrolment

- Indicator code: `SE.SEC.ENRR`
- Indicator name: School enrollment, secondary (% gross)
- Source: {'id': '2', 'value': 'World Development Indicators'}
- Source organisation: Data API, UN Educational, Scientific and Cultural Organization (UNESCO), uri: https://databrowser.uis.unesco.org/resources, note: The data are obtained through the UIS API.  Detailed documentation is available at: https://api.uis.unesco.org/api/public/documentation/, publisher: UNESCO Institute for Statistics (UIS), type: Bulk file (csv), date accessed: 2026-11-19, date published: 2026-11
- Available observations: 138 / 200
- Metadata file: `data\raw\metadata_secondary_enrolment.csv`

**Definition:** Gross enrollment ratio is the ratio of total enrollment, regardless of age, to the population of the age group that officially corresponds to the level of education shown. Secondary education completes the provision of basic education that began at the primary level, and aims at laying the foundations for lifelong learning and human development, by offering more subject- or skill-oriented instruction using more specialized teachers.

### Urban population

- Indicator code: `SP.URB.TOTL.IN.ZS`
- Indicator name: Urban population (% of total population)
- Source: {'id': '2', 'value': 'World Development Indicators'}
- Source organisation: World Urbanization Prospects, United Nations (UN), uri: https://population.un.org/wup/, note: United Nations Population Division's World Urbanization Prospects, National definitions, publisher: UN Population Division
- Available observations: 200 / 200
- Metadata file: `data\raw\metadata_urban_population.csv`

**Definition:** Urban population refers to people living in urban areas as defined by national statistical offices. The data are collected and smoothed by United Nations Population Division.

## Data coverage summary

| Variable | Available | Missing |
|---|---:|---:|
| PM2.5 exposure | 200 | 0 |
| Life expectancy | 200 | 0 |
| GDP per capita | 196 | 4 |
| Health expenditure | 192 | 8 |
| Secondary enrolment | 138 | 62 |
| Urban population | 200 | 0 |

## Complete-case analysis

The extended regression analysis uses 189 observations with complete data for all variables included in that model. The original research sample contains 200 observations.

## Important metadata limitation

Metadata documents indicator definitions and stated sources. It does not independently validate the accuracy of the underlying country-level observations or establish that all historical source series use the same methodology.
