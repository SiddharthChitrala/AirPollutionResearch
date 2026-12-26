# Complete Project Audit and Execution Report

> **Historical report:** This document records the 2026-12-25 audit and is not current status. Since this audit, the repository moved superseded scripts and old outputs to `legacy/`, revised the 189-record and Central African Republic reporting, updated the 189-record figures and labels, added the deliverable bibliography and build reproducibility fixes, and added this current documentation/testing pass.

**Project:** Association Between Ambient PM2.5 Air Pollution and Life Expectancy Across Countries and Economies in 2019  
**Audit date:** 2026-12-25  
**Project root:** `D:\Projects\AirPollutionResearch`  
**Python interpreter:** `.venv\Scripts\python.exe` (Python 3.15.3)  
**Pre-audit Git baseline:** `821e650f77feaad08351068834e7b23ce847c468`

## Executive assessment

The stated sample sizes, coverage, PM2.5 range, and all three HC3 regression results were independently reproduced from the retained files. The extended local pipeline now rebuilds the processed files without network access and regenerates the audits, analyses, figures and tables. Raw source files were not changed. Two final pipeline executions both returned success and verified 33 expected non-empty outputs; 31 output files were byte-identical between runs. The two intentionally time-stamped audit reports differ only in their run timestamps. The exploratory scatter plot now has an explicit seaborn bootstrap seed, and the publication PDF no longer embeds a run-time creation date.

This is a careful cross-sectional ecological analysis, not a causal study. It is **not yet submission-ready**: the residual distribution is strongly non-normal, the PM2.5 estimate is sensitive to influential observations, spatial/regional dependence is not modelled, and the exact local download date and historical WDI revision are unknown. The manuscript remains a collection of drafts rather than a complete journal submission.

## 1. Complete project inventory

The initial project contained 97 tracked files. Three audit deliverables were added: `results/pre_audit_sha256.csv`, `results/extended_model_test_diagnostics.csv`, and the root `README.md`; this report is the fourth addition. The final inventory is **101 files** outside `.git`, `.venv`, and Python cache directories.

### Root
- `README.md`
- `requirements.txt`

### `data/raw/` — 14 retained files
- `additional_variables_2019.csv`
- `gdp_per_capita_worldbank_2019.csv`
- `life_expectancy_worldbank.csv` (byte-identical to the canonical life-expectancy WDI export)
- `pm25_worldbank.csv` (byte-identical to the canonical PM2.5 WDI export)
- `metadata_gdp_per_capita.csv`
- `metadata_health_expenditure.csv`
- `metadata_secondary_enrolment.csv`
- `metadata_urban_population.csv`
- `API_EN.ATM.PM25.MC.M3_DS2_en_csv_v2_12701/API_EN.ATM.PM25.MC.M3_DS2_en_csv_v2_12701.csv`
- `API_EN.ATM.PM25.MC.M3_DS2_en_csv_v2_12701/Metadata_Country_API_EN.ATM.PM25.MC.M3_DS2_en_csv_v2_12701.csv`
- `API_EN.ATM.PM25.MC.M3_DS2_en_csv_v2_12701/Metadata_Indicator_API_EN.ATM.PM25.MC.M3_DS2_en_csv_v2_12701.csv`
- `API_SP.DYN.LE00.IN_DS2_en_csv_v2_372/API_SP.DYN.LE00.IN_DS2_en_csv_v2_372.csv`
- `API_SP.DYN.LE00.IN_DS2_en_csv_v2_372/Metadata_Country_API_SP.DYN.LE00.IN_DS2_en_csv_v2_372.csv`
- `API_SP.DYN.LE00.IN_DS2_en_csv_v2_372/Metadata_Indicator_API_SP.DYN.LE00.IN_DS2_en_csv_v2_372.csv`

### `data/processed/` — 2 files
- `air_pollution_life_expectancy_2019.csv`
- `air_pollution_life_expectancy_gdp_2019.csv`

### `src/` — all 30 Python scripts
- `analyse_data.py`
- `check_dataset_ranges.py`
- `check_pm25_minimum.py`
- `create_figure1.py`
- `create_indicator_metadata_audit.py`
- `create_publication_regression_table.py`
- `create_research_tables.py`
- `data_quality_audit.py`
- `download_additional_variables.py`
- `download_gdp.py`
- `download_indicator_metadata.py`
- `extended_influence_sensitivity.py`
- `extended_model_diagnostics.py`
- `extended_regression.py`
- `final_model_validation.py`
- `independent_data_quality_audit.py`
- `independent_model_replication.py`
- `indicator_metadata_audit_v2.py`
- `influence_sensitivity.py`
- `inspect_data.py`
- `inspect_outliers.py`
- `merge_gdp.py`
- `prepare_dataset.py`
- `regression_analysis.py`
- `regression_diagnostics.py`
- `run_research_pipeline.py`
- `sensitivity_analysis.py`
- `source_file_inventory.py`
- `verify_pipeline_consistency.py`
- `verify_source_values.py`

### `results/` — 29 files
- `correlation_results.csv`
- `data_quality_audit.txt`
- `descriptive_statistics.csv`
- `extended_influence_sensitivity.csv`
- `extended_model_comparison.csv`
- `extended_model_excluded.csv`
- `extended_model_influence.csv`
- `extended_model_test_diagnostics.csv`
- `extended_model_vif.csv`
- `independent_coverage_audit.csv`
- `independent_model_replication.csv`
- `independent_range_audit.csv`
- `independent_research_dataset.csv`
- `indicator_metadata_audit.csv`
- `indicator_metadata_audit_v2.csv`
- `influence_sensitivity_results.csv`
- `predictor_correlations.csv`
- `pre_audit_sha256.csv`
- `regression_coefficients.csv`
- `regression_diagnostics.csv`
- `regression_model_comparison.csv`
- `sensitivity_analysis_results.csv`
- `source_file_inventory.txt`
- `table1_descriptive_statistics.csv`
- `table2_correlations.csv`
- `table3_model_summary.csv`
- `table3_publication_regression.csv`
- `table3_regression_results.csv`
- `table4_influence_sensitivity.csv`

### `figures/` — 9 files
- `cooks_distance.png`
- `extended_model_residual_diagnostics.png`
- `figure1_pm25_life_expectancy.pdf`
- `figure1_pm25_life_expectancy.png`
- `life_expectancy_distribution.png`
- `pm25_distribution.png`
- `pm25_life_expectancy_scatter.png`
- `regression_residual_distribution.png`
- `regression_residuals.png`

### `manuscript/` — 15 files
- `data_provenance.md`
- `discussion_section_draft.md`
- `figure1_caption.md`
- `independent_data_quality_audit.md`
- `indicator_metadata.md`
- `indicator_metadata_audit.md`
- `indicator_metadata_audit_v2.md`
- `methods_section_draft.md`
- `multicollinearity_diagnostics.md`
- `project_audit_report.md`
- `reproducibility_record.md`
- `results_section_draft.md`
- `statistical_results_record.md`
- `strengths_and_limitations.md`
- `table3_publication_regression.md`

## 2. Python script audit

All 30 Python files were read. All parsed successfully with the project interpreter's AST parser (0 syntax errors). The roles and execution decisions are:

| Classification | Scripts / findings |
|---|---|
| Master production pipeline | `run_research_pipeline.py`; expanded to 16 local, ordered stages and non-empty output checks. It uses `sys.executable`, so child scripts run under the caller's interpreter. |
| Data preparation | `prepare_dataset.py`, `merge_gdp.py`; both executed. They rebuild the processed files byte-identically from retained local inputs. |
| Source downloaders (not run) | `download_gdp.py`, `download_additional_variables.py`, `download_indicator_metadata.py`; they use network requests and can replace files under `data/raw/`. These are intentionally excluded from the local production pipeline. |
| Data/source validation | `source_file_inventory.py`, `data_quality_audit.py`, `independent_data_quality_audit.py`, `verify_pipeline_consistency.py`, `verify_source_values.py`, `check_dataset_ranges.py`, `check_pm25_minimum.py`. They ran successfully in the pipeline or as read-only checks. |
| Primary statistical analysis | `independent_model_replication.py`, `extended_model_diagnostics.py`, `final_model_validation.py`, `extended_influence_sensitivity.py`, `sensitivity_analysis.py`, `analyse_data.py`. These ran in the expanded pipeline. |
| Tables and figures | `create_research_tables.py`, `create_figure1.py`, `create_publication_regression_table.py`; all ran in the pipeline. |
| Exploratory/read-only | `inspect_data.py`, `inspect_outliers.py`; both ran successfully and did not write source files. |
| Compatibility/legacy or duplicate analyses | `create_indicator_metadata_audit.py` was repaired and run, but the pipeline uses the v2 metadata audit. `regression_analysis.py`, `extended_regression.py`, `regression_diagnostics.py`, and `influence_sensitivity.py` are retained older/duplicate analyses and were not used as current production outputs. See the legacy-artifact note below. |

Key code corrections:
- Metadata readers now recognize both World Bank API-style lowercase fields and bulk-export uppercase fields. Coverage is calculated from the joined 200-record sample rather than copied from constants; both historical metadata report filenames are regenerated without the former `None` fields.
- The data-quality report now shows ranges for the full research sample separately from the 189-case extended complete-case sample. This resolves the prior apparent discrepancy where the complete-case PM2.5 minimum (3.7824) was mistaken for the full-sample minimum (1.8464).
- Non-positive observed GDP is rejected before log transformation in the data-quality path. The independent replication independently validates GDP positivity; all 189 model records have positive GDP.
- The publication regression table now includes HC3 standard errors and 95% confidence intervals.
- `analyse_data.py` now fixes the seaborn bootstrap seed (`2026`) for its plotted regression confidence band. `create_figure1.py` suppresses PDF creation/modification timestamps.
- The master pipeline reconstructs local processed datasets first, includes source/metadata/data audits and the former exploratory/table-generation stages, and verifies 33 expected outputs.

Known code limitation: some standalone older/duplicate model scripts calculate `log(gdp_per_capita)` without their own positivity guard. The master pipeline runs the explicit data-quality positivity check before those production model stages, and the observed data are positive. Do not run these older scripts as an alternative primary pipeline without adding the same guard and checking their sample definition.

## 3. Data-quality verification

### Dataset integrity and coverage

- Core and GDP-merged research files: 200 rows each; 200 unique, non-missing `country_code` values; 0 duplicate codes.
- Additional-variable file: 261 rows; 261 unique codes. Its rows outside the 200-record research sample were not added to the research sample.
- Core data and GDP dataset agree on country, PM2.5 and life expectancy for all 200 records. The additional-variable merge is one-to-one for the study codes, with no unmatched research records.
- Raw WDI files have 266 unique codes and no duplicate codes. Their 2019 values are non-missing for 248 PM2.5 records and 265 life-expectancy records before the research sample filter.
- WDI exports include an empty trailing `Unnamed` column; the preparation workflow selects named columns, so it does not enter the research data.
- The project contains 200 World Bank country/economy records, not 200 sovereign states. The retained region-based World Bank metadata filter includes territories/economies such as Greenland.

| Variable | Available / 200 | Missing / 200 |
|---|---:|---:|
| PM2.5 | 200 | 0 |
| Life expectancy | 200 | 0 |
| GDP per capita | 196 | 4 |
| Health expenditure (% GDP) | 192 | 8 |
| Secondary enrolment | 138 | 62 |
| Urban population (%) | 200 | 0 |

The 189 complete cases require PM2.5, life expectancy, positive GDP per capita, health expenditure and urban population. Eleven records are excluded for covariate missingness: ASM, BMU, ERI, GRL, GUM, PRK, MNP, PRI, SSD, VIR and YEM. No observations were removed for being extreme or influential. Four records lack GDP, eight lack health expenditure, and one is missing both.

Secondary enrolment is not in the three main regression models because coverage is only 138/200. Requiring it along with the other model covariates yields 136 complete observations, 53 fewer than the common N=189 sample. An exploratory five-covariate fit on N=136 gives PM2.5 coefficient +0.0443, HC3 SE 0.0288, p=0.124, 95% CI [-0.0121, 0.1007]; it is not substituted for or directly compared as if it used the same sample.

### Verified ranges and descriptive values

| Variable | N | Mean | SD | Min | Max |
|---|---:|---:|---:|---:|---:|
| PM2.5 (µg/m³) | 200 | 21.780 | 14.748 | 1.846 (Greenland) | 99.859 (Qatar) |
| Life expectancy (years) | 200 | 72.433 | 7.978 | 31.530 (Central African Republic) | 86.151 (Monaco) |
| GDP per capita (current US$) | 196 | 16,542.029 | 24,520.841 | 234.311 (Burundi) | 197,142.549 (Monaco) |
| Health expenditure (% GDP) | 192 | 6.523 | 3.182 | 2.127 (Bangladesh) | 22.223 (Tuvalu) |
| Secondary enrolment (gross %) | 138 | 90.396 | 26.124 | 20.193 (Chad) | 156.635 (Belgium) |
| Urban population (%) | 200 | 60.741 | 22.991 | 13.928 (Papua New Guinea) | 100.000 (Bahrain) |

The PM2.5 minimum was independently checked in raw, processed and audited datasets: 1.84640110547822 in Greenland; maximum 99.8585340961987 in Qatar. Gross secondary enrolment can exceed 100%; it is not treated as a percentage capped at 100.

## 4. Source metadata and provenance

All six World Bank indicator codes, names, units and stated upstream organizations were checked in retained metadata and against current World Bank API metadata. The retained source metadata identifies:

| Variable | Code | Unit | Stated upstream source |
|---|---|---|---|
| PM2.5 exposure | `EN.ATM.PM25.MC.M3` | µg/m³ | Global Burden of Disease Study 2023 / IHME |
| Life expectancy at birth | `SP.DYN.LE00.IN` | years | UN World Population Prospects, national statistical offices and Eurostat |
| GDP per capita | `NY.GDP.PCAP.CD` | current US$ per person | national statistical organizations/central banks, OECD national accounts and World Bank staff estimates |
| Current health expenditure | `SH.XPD.CHEX.GD.ZS` | % GDP | WHO Global Health Expenditure Database |
| Secondary school enrolment | `SE.SEC.ENRR` | gross enrolment ratio (%) | UNESCO Institute for Statistics |
| Urban population | `SP.URB.TOTL.IN.ZS` | % total population | UN World Urbanization Prospects |

The current API's separate `unit` property is blank for these indicator records; units above are taken from indicator names and definitions. The PM2.5 World Bank metadata glossary explicitly states micrograms per cubic metre. The two retained WDI bulk exports say `Last Updated Date = 2026-12-16`; this is neither the 2019 observation year nor a local download date.

The PM2.5 source is specifically the GBD 2023 air-pollution exposure estimates/risk curves, covering 1990–2023. The official IHME GHDx record lists publication year 2026, publication date 2026-01-23, publisher IHME, and DOI `10.6069/K4TW-Q814`. The `date accessed: 2026-04-03` text in the retained World Bank source organization string belongs to the upstream source metadata, not this project's download event. The GHDx record describes a non-commercial user agreement; confirm the applicable IHME terms for the intended journal/commercial reuse.

Official references checked:
- [World Bank PM2.5 WDI metadata](https://databank.worldbank.org/metadataglossary/world-development-indicators/series/EN.ATM.PM25.MC.M3)
- [IHME GHDx GBD 2023 air-pollution record](https://ghdx.healthdata.org/record/ihme-data/gbd-2023-air-pollution-exposure-estimates-1990-2023)
- [World Bank Indicators API v2](https://api.worldbank.org/v2/)

The exact local download/request date, historical WDI revision identifier and original API JSON bodies are not retained. File-system modified times are not claimed to be download dates. SHA-256 values for the 14 current raw files are in `results/source_file_inventory.txt`. `results/pre_audit_sha256.csv` records all 97 original files with their original commit and hashes; all 14 raw-file hashes still match.

## 5. Statistical validation

All three OLS models use the same N=189 sample and HC3 heteroscedasticity-robust standard errors. The results independently reproduced from the audited research dataset are:

| Model | PM2.5 coefficient (years per 1 µg/m³) | HC3 SE | p | 95% CI | R² | Adjusted R² | AIC |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1: PM2.5 only | -0.139764 | 0.064538 | 0.030341 | [-0.266256, -0.013272] | 0.064810 | 0.059809 | 1314.404 |
| 2: PM2.5 + log GDP | +0.020099 | 0.023499 | 0.392393 | [-0.025959, +0.066157] | 0.675037 | 0.671543 | 1116.623 |
| 3: PM2.5 + log GDP + health expenditure + urban population | +0.009266 | 0.027197 | 0.733314 | [-0.044038, +0.062571] | 0.677418 | 0.670405 | 1119.234 |

These match the previously stated estimates. Model 1 is the unadjusted descriptive association; Models 2 and 3 show staged conditional associations. This hierarchy is justified by the research question and covariate interpretation, not selected by PM2.5 p-value or best fit. Model 3 increases R² over Model 2 by 0.002381, decreases adjusted R² by 0.001138 and increases AIC by 2.610. The joint HC3 Wald test for the two added covariates gives p=0.539. Fit statistics do not establish causality or settle model choice.

At a 10 µg/m³ contrast, Model 1 corresponds to -1.398 years (95% CI [-2.663, -0.133]); Model 3 corresponds to +0.093 years (95% CI [-0.440, +0.626]). These are cross-sectional fitted contrasts, not effects of changing pollution. Practical size and uncertainty should be considered alongside p-values.

Correlations:
- Full 200-record core sample: Pearson r=-0.274919 (p=8.16×10⁻⁵); Spearman rho=-0.376863 (p=3.79×10⁻⁸).
- Common N=189 model sample: Pearson r=-0.254578 (p=0.000408); Spearman rho=-0.357655 (p=4.36×10⁻⁷).

Diagnostics and sensitivity:
- VIFs: PM2.5 1.380; log GDP 2.266; health expenditure 1.268; urban population 2.076. No severe multicollinearity indicated under the common VIF<5 screening convention.
- Breusch–Pagan LM p=0.0850 (F p=0.0848): no rejection at 5%, not proof of constant variance. HC3 is still used.
- Ramsey RESET (power 2) F=0.4286, p=0.5135: no rejection of that test, not proof of correct form.
- Quadratic PM2.5 sensitivity term: coefficient -0.001513, HC3 SE 0.001710, p=0.3763, 95% CI [-0.004865, +0.001839].
- Jarque–Bera residual statistic 940.321, p=6.49×10⁻²⁰⁵: residuals are markedly non-normal. The Central African Republic residual is about -30.30 years (externally studentized -7.61).
- Cook's-distance screen 4/n=0.02116 flags 8 observations; leverage screen 2k/n=0.05291 flags 15. These are screening heuristics, not deletion rules. All cases remain in the main models.
- Excluding all eight Cook-flagged observations gives coefficient +0.039845, HC3 SE 0.019994, p=0.046273, 95% CI [0.000658, 0.079032], N=181. The estimate is sensitive; this is not selected as the primary result.
- Durbin–Watson = 1.9139 is recorded but not interpreted because the cross-section has no natural order.

## 6. Reproducibility report

### Pipeline stages

The final local pipeline, `src/run_research_pipeline.py`, runs these 16 stages in order:
1. Inventory retained raw sources.
2. Prepare the core 2019 dataset.
3. Merge retained GDP data.
4. Run the core data-quality audit.
5. Run the independent data-quality audit.
6. Audit indicator metadata and recompute coverage.
7. Verify pipeline dataset consistency.
8. Create core descriptive analyses.
9. Run percentile-correlation sensitivity.
10. Independently replicate the three models.
11. Run predictor-correlation and VIF diagnostics.
12. Run model, residual and influence diagnostics.
13. Run influence sensitivity.
14. Create detailed research tables.
15. Create Figure 1.
16. Create the publication regression table.

### Observed execution

- Original 8-stage pipeline (before its expansion): completed successfully with the specified interpreter and regenerated all original expected outputs.
- `prepare_dataset.py` and `merge_gdp.py`: completed; each processed CSV matched its original pre-audit SHA-256 exactly.
- Final 16-stage pipeline: ran twice consecutively after corrections; both exit codes were 0, both printed final success, and all 33 expected outputs were non-empty.
- Between the two final runs, 31 of 33 outputs were byte-identical. The only differing files were `results/source_file_inventory.txt` and `manuscript/independent_data_quality_audit.md`, both intentionally containing run timestamps. All numerical result files and generated figure files were byte-identical after the seed/PDF metadata correction.
- All 14 raw files match the pre-audit SHA-256 manifest; no raw source was altered.
- Safe read-only checks `inspect_data.py`, `inspect_outliers.py`, `verify_source_values.py`, `check_dataset_ranges.py` and `check_pm25_minimum.py` completed successfully.
- `indicator_metadata_audit_v2.py`, the repaired compatibility `create_indicator_metadata_audit.py`, and `data_quality_audit.py` completed successfully.
- All 30 scripts passed AST parsing. `pip check` found no broken requirements. `pip install --dry-run --no-deps -r requirements.txt` exited 0.

Download scripts were not run because they require network and can overwrite raw files. The older/duplicate regression and diagnostic scripts were not run as production because their definitions or outputs use a different N=196 sample or duplicate the current analysis. Their presence and limitations are retained below rather than deleting research files.

`requirements.txt` is a UTF-16 encoded, pip-readable snapshot of 117 packages, including development/notebook packages; it is not a minimal project dependency list. A clean-environment install and independent reproduction were not run. No automated test suite is present. No stochastic analysis is used; the only bootstrap is the exploratory plot confidence band, now seeded.

## 7. Manuscript, tables and figures consistency

- Sample size and coverage now distinguish the 200-record core sample from the common 189-case regression sample. The 11 excluded codes and low secondary-enrolment coverage are documented.
- Source documentation distinguishes the 2019 observation year from WDI update date, upstream publication/access dates and unknown local retrieval date. WDI economy records are not called sovereign countries.
- All model coefficients, HC3 SEs, p-values, CIs, R², adjusted R² and AIC values in the retained replication output match the manuscript records.
- The publication regression table contains 95% CIs, HC3 SEs and significance markers. Figure 1's N=189 and Pearson r=-0.255 are consistent with its plotted sample and caption. PNG figures are 300 dpi; Figure 1 is 2970×2070 px. Its PDF is valid and no longer stores a variable creation date.
- The manuscript now reports non-normal residuals, test limitations and influence sensitivity without asserting that diagnostics prove assumptions or that a significant coefficient is a practical or causal effect.
- `indicator_metadata_audit.md` previously had `None` fields for the two bulk metadata schemas; it is now regenerated with the correct codes, definitions, sources, units and data-derived coverage.
- `data_quality_audit.txt` now displays full-sample ranges separately from complete-case ranges.
- Encoding corruption in the project tree within `data_provenance.md` was removed. A top-level README was added with local execution instructions.

### Retained legacy output note

Useful older outputs were not deleted. `regression_coefficients.csv`, `regression_model_comparison.csv`, `regression_diagnostics.csv`, and `influence_sensitivity_results.csv` are historical outputs from older Model 1/2 analyses that used N=196. `regression_residuals.png`, `regression_residual_distribution.png` and `cooks_distance.png` correspond to that older diagnostic path. `extended_model_comparison.csv` uses “Model A/B” labels for estimates equivalent to current Models 2/3. These files are not used by the current manuscript table or expanded pipeline. Preserve them, but move them to a clearly named `legacy/` location or add a `legacy_` prefix in a future separately documented reorganization.

Other duplication: the two PM2.5 and life-expectancy aliases are exact byte copies of canonical WDI exports. Both metadata audit report versions are retained for compatibility but now agree.

## 8. Corrections made

1. Recorded pre-audit hashes for all 97 original tracked files and linked them to the baseline Git commit.
2. Expanded the master pipeline to rebuild processed data from retained local files, run the audits/analyses in order and verify all 33 expected outputs.
3. Corrected metadata schema parsing and replaced hard-coded coverage with calculated research-sample coverage.
4. Corrected full-sample vs complete-case range reporting and added a positive-GDP check before log transformation in the data-quality audit.
5. Added persistent diagnostic output for BP, RESET, Jarque–Bera, joint HC3 Wald, quadratic PM2.5 sensitivity and Durbin–Watson; extended influence output now includes externally studentized residuals and reports leverage/Cook flag counts.
6. Added HC3 confidence intervals and variable-scale notes to the publication table.
7. Seeded seaborn's bootstrap confidence band and removed PDF creation-time metadata for reproducible figures.
8. Updated provenance, methods, results, discussion, limitations, metadata and reproducibility drafts to state verified values, model hierarchy, limitations, non-causal interpretation and data-vintage distinctions.
9. Added `README.md` and this complete audit report. No raw data was modified and no useful file was deleted.

## 9. Unresolved limitations

- The exact local download/request date, historical WDI revision identifier and original API JSON responses are unavailable. The exact remote acquisition event cannot be reproduced.
- Residuals are markedly non-normal and the PM2.5 estimate shifts under influence sensitivity. HC3 does not solve influential observations, omitted-variable bias or misspecification.
- Cross-economy spatial/regional dependence is not modelled; HC3 handles heteroscedasticity but not all forms of dependence.
- Complete-case analysis drops 11/200 for the extended models; missingness could be systematic. Secondary enrolment is only available for 138/200.
- The cross-sectional ecological design cannot establish temporal or individual-level relationships or causal effects. GDP, health spending and urbanization do not remove all confounding, and adjustment variables may have complex causal roles.
- IHME's upstream GHDx terms should be checked for the intended publication and distribution.
- A clean-environment dependency install and independent reproduction were not performed; no automated tests are present. The 117-package requirements snapshot may be unnecessarily broad for a clean research environment.
- Older scripts and output files remain at their original paths for preservation and may be mistaken for current results unless clearly marked or moved in a future change.
- The available manuscript files are section drafts and audit records, not a single complete journal manuscript with a final abstract/introduction and journal-formatted references.

## 10. Final execution report

| Script/stage | Status | Notes |
|---|---|---|
| `prepare_dataset.py` | PASS | Rebuilt 200-record core file; byte-identical to pre-audit file. |
| `merge_gdp.py` | PASS | Rebuilt 200-record GDP file; 4 missing GDP values; byte-identical to pre-audit file. |
| `source_file_inventory.py` | PASS | Inventory records 14 retained raw files and hashes. |
| `data_quality_audit.py` | PASS | 200 core, 189 extended complete cases; full and complete-case ranges distinguished. |
| `independent_data_quality_audit.py` | PASS | Recalculated coverage/ranges; no duplicates or unmatched study codes. |
| `indicator_metadata_audit_v2.py` | PASS | Six codes validated; coverage recalculated from joined local data. |
| `verify_pipeline_consistency.py` | PASS | Dataset values and 189-code complete-case sample agree. |
| `analyse_data.py`, `sensitivity_analysis.py` | PASS | Core N=200 descriptive/correlation outputs; seeded bootstrap plot. |
| `independent_model_replication.py` | PASS | Three N=189 HC3 models match reported values. |
| `extended_model_diagnostics.py` | PASS | Predictor correlations and VIF saved. |
| `final_model_validation.py` | PASS | Residual tests, influence, leverage, quadratic sensitivity and diagnostic CSV saved. |
| `extended_influence_sensitivity.py` | PASS | Full N=189 plus case-deletion sensitivities saved. |
| `create_research_tables.py`, `create_figure1.py`, `create_publication_regression_table.py` | PASS | Tables, Figure 1 PNG/PDF and publication table regenerated. |
| Final pipeline | PASS twice | 16 stages; 33/33 expected outputs exist and are non-empty. |
| Safe read-only checks | PASS | `inspect_data.py`, `inspect_outliers.py`, `verify_source_values.py`, `check_dataset_ranges.py`, `check_pm25_minimum.py`. |
| Download/legacy scripts | NOT RUN | Network/overwrite risk or known historical sample mismatch/duplication; see code audit. |

## 11. Final project structure

```text
AirPollutionResearch/
|-- README.md
|-- requirements.txt
|-- data/
|   |-- raw/            (14 retained files, including two exact aliases)
|   `-- processed/      (2 rebuilt datasets)
|-- src/                (30 scripts; master pipeline plus retained legacy scripts)
|-- results/            (29 files, including pre-audit hashes and diagnostic tests)
|-- figures/            (9 files; current publication figure plus retained older diagnostics)
`-- manuscript/         (15 documents, including this report and section drafts)
```

Recommended later organization: keep immutable sources in `data/raw/`; isolate older N=196 outputs in an explicitly named `legacy/` folder without deleting them; keep the master pipeline's current outputs together; add automated smoke/regression tests and a minimal dependency file only after validating a clean environment. This report does not move or delete existing research files.

## 12. Publication-readiness assessment

**Assessment: promising, audited and computationally reproducible from retained files, but not submission-ready yet.** The strongest result is a reproducible description of how the negative unadjusted association attenuates after socioeconomic adjustment. The estimates and uncertainty are transparent, and the report does not make causal claims. Before submission, the researcher should address the limitations above in the manuscript, verify IHME license terms, document the acquisition date if it can still be evidenced, complete the journal-format manuscript and references, and obtain an independent statistical review focused on residual/influence sensitivity and cross-economy dependence. Do not treat the Model 1 p-value or the Cook-flagged sensitivity p-value as grounds for causal or model-selection claims.
