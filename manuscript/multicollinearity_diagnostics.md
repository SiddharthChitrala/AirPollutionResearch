# Multicollinearity Diagnostics

**Study:** Country-level PM2.5 exposure and life expectancy, 2019  
**Author:** Sai Siddharth Kumar Chitrala  
**Diagnostic sample:** 189 complete observations

## Method

Multicollinearity was assessed using pairwise Pearson correlations among the four predictors and variance inflation factors (VIFs).

The predictors were:
- PM2.5 exposure
- Natural logarithm of GDP per capita
- Health expenditure as a percentage of GDP
- Urban population as a percentage of total population

VIFs were calculated using the complete-case sample used for the extended regression model, with an intercept included in the design matrix.

## Results

| Predictor | VIF |
|---|---:|
| PM2.5 exposure | 1.380 |
| Log GDP per capita | 2.266 |
| Health expenditure (% GDP) | 1.268 |
| Urban population (%) | 2.076 |

The largest VIF was 2.266 for log GDP per capita. All VIFs were below 5, suggesting that severe multicollinearity was not apparent under this screening criterion.

The largest pairwise predictor correlation was between log GDP per capita and urban population (r = 0.689).

## Sample selection

The analysis began with 200 economy records. Eleven were excluded from the extended model because at least one required variable was missing, leaving 189 complete observations.

## Reproducibility

The analysis was implemented in:

`src/extended_model_diagnostics.py`

The script saves:
- `results/predictor_correlations.csv`
- `results/extended_model_vif.csv`
- `results/extended_model_excluded.csv`

The diagnostic script was rerun successfully. The resulting sample size and VIF values matched the previously recorded results.

## Interpretation

The VIF results do not indicate severe multicollinearity among the four predictors in the extended model. These diagnostics do not establish that the model is correctly specified or free from other sources of bias.