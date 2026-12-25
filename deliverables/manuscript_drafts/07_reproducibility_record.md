# Research Reproducibility Record

**Project:** Country-level PM2.5 exposure and life expectancy, 2019  
**Author:** Sai Siddharth Kumar Chitrala  
**Project directory:** `D:\Projects\AirPollutionResearch`

## 1. Computing environment

| Component | Version / configuration |
|---|---|
| Operating system | Windows, 64-bit |
| Python | 3.15.3 |
| pip | 26.3.1 |
| pandas | 3.1.2 |
| NumPy | 2.5.5 |
| SciPy | 1.18.1 |
| statsmodels | 0.15.0 |
| matplotlib | 3.11.2 |
| scikit-learn | 1.10.0 |
| seaborn | 0.13.2 |
| tabulate | 0.10.0 |

The project uses a local Python virtual environment at `.venv`. The Python executable and pip installation were verified to resolve to this environment.

The complete package list is recorded in the project-root `requirements.txt` file.

## 2. Data sources

The study uses World Bank World Development Indicators (WDI) data for 2019.

| Variable | Indicator code |
|---|---|
| PM2.5 exposure | EN.ATM.PM25.MC.M3 |
| Life expectancy at birth | SP.DYN.LE00.IN |
| GDP per capita | NY.GDP.PCAP.CD |
| Health expenditure (% GDP) | SH.XPD.CHEX.GD.ZS |
| Secondary school enrolment | SE.SEC.ENRR |
| Urban population (%) | SP.URB.TOTL.IN.ZS |

## 3. Dataset preparation

The core dataset contains 200 economy records. Data were merged using World Bank economy/country codes.

The independently audited combined dataset contains 200 records and eight columns. No duplicate economy codes or missing identifiers were found.

Variable coverage:
- PM2.5: 200 observations.
- Life expectancy: 200 observations.
- GDP per capita: 196 observations.
- Health expenditure: 192 observations.
- Secondary enrolment: 138 observations.
- Urban population: 200 observations.

No missing values were imputed. Complete-case analysis was used for regression models.

## 4. Statistical analysis

The study uses:
- Pearson correlation.
- Spearman rank correlation.
- Ordinary least squares regression.
- HC3 heteroscedasticity-robust standard errors.
- 95% confidence intervals.
- Breusch–Pagan heteroscedasticity test.
- Ramsey RESET specification test.
- Variance inflation factors.
- Cook's distance and leverage diagnostics.
- Influence sensitivity analyses.

The three regression models were evaluated on a common complete-case sample of 189 observations.

## 5. Verified diagnostic findings

The extended model's VIF values were:

| Predictor | VIF |
|---|---:|
| PM2.5 | 1.380 |
| Log GDP per capita | 2.266 |
| Health expenditure | 1.268 |
| Urban population | 2.076 |

The results do not indicate severe multicollinearity under a VIF threshold of 5.

The Breusch–Pagan test returned p = 0.085, and the Ramsey RESET test returned p = 0.514.

Influence diagnostics identified several observations for sensitivity analysis. These observations were not automatically removed from the primary model.

## 6. Reproducibility files

Important project files include:

- `requirements.txt`
- `manuscript/data_provenance.md`
- `manuscript/indicator_metadata.md`
- `manuscript/independent_data_quality_audit.md`
- `manuscript/multicollinearity_diagnostics.md`
- `manuscript/statistical_results_record.md`
- `src/independent_data_quality_audit.py`
- `src/independent_model_replication.py`
- `src/extended_model_diagnostics.py`
- `src/final_model_validation.py`

Key outputs are stored in `results/` and `figures/`.

## 7. Interpretation and limitations

This is an observational, cross-sectional ecological study. The results describe associations between economy-level indicators and must not be interpreted as evidence of causation or individual-level relationships.

Missing covariate data reduce the regression sample. Results may also be sensitive to influential observations, model specification, and the selected data vintage.

## 8. Verified execution and remaining provenance limits

The updated local master pipeline is `src/run_research_pipeline.py`. It rebuilds the two processed datasets from retained local files, inventories raw inputs, audits data and metadata, checks dataset consistency, generates descriptive/correlation and sensitivity outputs, independently fits the three common-sample regressions, writes model diagnostics, and regenerates figures and tables. It does not download or overwrite raw sources. The pipeline was run successfully before and after the audit changes using the project `.venv` interpreter.

The pre-audit file manifest is `results/pre_audit_sha256.csv`; it records the original 97 tracked files and their baseline Git commit. The source-specific manifest is `results/source_file_inventory.txt`. The processed core and GDP datasets rebuilt byte-identically to their pre-audit versions, and raw files remained unchanged during the rebuild.

The installed analysis package versions are recorded above and pinned in `requirements.txt`; pip's dry-run parser check succeeded. That file is a 117-package environment snapshot, not a minimal direct-dependency specification. A clean-environment installation and independent reproduction were not run.

Still unresolved: the exact local download/request date for the retained files, the historical WDI revision identifier, and the original JSON/API responses are not recorded. Accordingly, the analysis is reproducible from retained files, but the remote data-acquisition event and exact historic data vintage are not independently reproducible. No stochastic step is used, so no random seed is required.