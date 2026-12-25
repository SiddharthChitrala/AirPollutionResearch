
# Statistical Results and Independent Replication Record

**Study:** Country-level PM2.5 exposure and life expectancy, 2019  
**Author:** Sai Siddharth Kumar Chitrala  
**Replication date:** 25 December 2026

## 1. Analysis sample

The independently audited dataset contained 200 World Bank economy records.

The common complete-case sample for the three regression models contained 189 observations.

No observations were automatically removed because of outlier or influence diagnostics.

## 2. Regression results

All three models were estimated using ordinary least squares with HC3 heteroscedasticity-robust standard errors.

### Model 1: Unadjusted

- PM2.5 coefficient: -0.1398
- HC3 standard error: 0.0645
- p-value: 0.0303
- 95% confidence interval: -0.2663 to -0.0133
- R-squared: 0.0648

### Model 2: Adjusted for GDP

- PM2.5 coefficient: 0.0201
- HC3 standard error: 0.0235
- p-value: 0.3924
- 95% confidence interval: -0.0260 to 0.0662
- Log GDP coefficient: 4.7939
- R-squared: 0.6750
- Adjusted R-squared: 0.6715
- AIC: 1116.6234

### Model 3: Extended model

- PM2.5 coefficient: 0.0093
- HC3 standard error: 0.0272
- p-value: 0.7333
- 95% confidence interval: -0.0440 to 0.0626
- Log GDP coefficient: 4.5241
- Health expenditure coefficient: -0.0595
- Urban population coefficient: 0.0243
- R-squared: 0.6774
- Adjusted R-squared: 0.6704
- AIC: 1119.2336

All models used 189 observations.

## 3. Diagnostic results

- Breusch-Pagan test p-value: 0.085
- Ramsey RESET test p-value: 0.5135
- Durbin-Watson statistic: 1.9139
- Eight observations exceeded the Cook's distance threshold.

HC3 robust standard errors were used throughout.

## 4. Interpretation

The unadjusted analysis identified a statistically significant negative cross-country association between PM2.5 exposure and life expectancy.

After adjustment for GDP per capita, the PM2.5 coefficient became small and statistically non-significant. It remained non-significant in the extended model.

These findings describe observational, country-level associations. They do not establish causality or individual-level relationships.

## 5. Reproducibility

Independent replication script:

`src/independent_model_replication.py`

Input dataset:

`results/independent_research_dataset.csv`

Output:

`results/independent_model_replication.csv`

The independently reproduced coefficients, robust standard errors, p-values, confidence intervals, sample sizes and model fit statistics matched the previous analysis.
