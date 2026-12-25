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