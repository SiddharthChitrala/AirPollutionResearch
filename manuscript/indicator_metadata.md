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