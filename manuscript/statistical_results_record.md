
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

## 3. Diagnostic and model-comparison results

- Breusch–Pagan LM p-value: 0.0850 (F-test p = 0.0848); this does not prove homoscedasticity.
- Ramsey RESET F p-value: 0.5135; this does not prove correct functional form.
- Jarque–Bera residual normality statistic: 940.32, p = 6.49 × 10⁻²⁰⁵; the residual distribution is markedly non-normal.
- Quadratic PM2.5 sensitivity term: coefficient = -0.00151, HC3 SE = 0.00171, p = 0.3763, 95% CI [-0.00486, 0.00184].
- Eight observations exceeded the heuristic Cook's-distance threshold 4/n = 0.0212; 15 exceeded the leverage screen 2k/n = 0.0529. All were retained in the main models.
- Adding health expenditure and urban population to Model 2 changed R² by +0.0024, adjusted R² by -0.0011, and AIC by +2.61. The adjusted model's joint HC3 Wald test for those two added terms returned p = 0.539.

HC3 robust standard errors were used for regression inference. Durbin–Watson was 1.9139, but it is not interpreted because the cross-section has no natural observation order.

Excluding all eight Cook-flagged observations produced PM2.5 coefficient = 0.0398, HC3 SE = 0.0200, p = 0.0463, 95% CI [0.0007, 0.0790], N = 181. This is reported only as an influence sensitivity check.

For scale, a 10 µg/m³ difference corresponds to -1.40 years (95% CI [-2.66, -0.13]) in Model 1 and +0.09 years (95% CI [-0.44, +0.63]) in Model 3. These are fitted cross-sectional contrasts, not causal changes.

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
