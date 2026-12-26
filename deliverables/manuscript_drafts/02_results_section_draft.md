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