# Table 3. Regression analysis

**Outcome:** Life expectancy at birth (years)

**Study year:** 2019

**Sample:** 189 World Bank economy observations.

**Estimator:** Ordinary least squares (OLS).

**Standard errors:** HC3 heteroscedasticity-robust standard errors.

| Variable                   | Model 1: PM2.5 only                  | Model 2: PM2.5 + log GDP            | Model 3: Extended model             |
|:---------------------------|:-------------------------------------|:------------------------------------|:------------------------------------|
| PM2.5 exposure             | -0.1398* (0.0645) [-0.2663, -0.0133] | 0.0201 (0.0235) [-0.0260, 0.0662]   | 0.0093 (0.0272) [-0.0440, 0.0626]   |
| Log GDP per capita         | —                                    | 4.7939*** (0.2523) [4.2994, 5.2883] | 4.5241*** (0.3803) [3.7788, 5.2693] |
| Health expenditure (% GDP) | —                                    | —                                   | -0.0595 (0.1596) [-0.3722, 0.2532]  |
| Urban population (%)       | —                                    | —                                   | 0.0243 (0.0222) [-0.0191, 0.0677]   |
| Observations               | 189                                  | 189                                 | 189                                 |
| R-squared                  | 0.0648                               | 0.6750                              | 0.6774                              |
| Adjusted R-squared         | 0.0598                               | 0.6715                              | 0.6704                              |
| AIC                        | 1314.40                              | 1116.62                             | 1119.23                             |

**Notes:** Coefficients are reported with HC3 robust standard errors
in parentheses and 95% confidence intervals in brackets. The PM2.5
coefficient is the conditional difference in life expectancy (years)
per 1 µg/m³ difference in PM2.5; log GDP is the natural logarithm of
GDP per capita in current US dollars. Estimates are observational
associations, not causal effects.

* p < 0.05; ** p < 0.01; *** p < 0.001.

A dash indicates that the variable was not included in that model.
