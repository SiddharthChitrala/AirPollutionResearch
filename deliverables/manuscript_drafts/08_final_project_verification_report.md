# Final Independent Project Verification Report

> **Historical report:** This document records the 2026-12-25 verification and is not current status. Since this verification, superseded files were moved to `legacy/`, Central African Republic sensitivity was added to the results and limitations, 189-record plots and labels were updated, the UK label was repositioned, the deliverables bibliography and figure paths were fixed, and these current documentation/testing changes were made.

**Project:** Association Between Ambient PM2.5 Air Pollution and Life Expectancy Across Countries and Economies in 2019  
**Verification date:** 2026-12-25  
**Project root:** `D:\Projects\AirPollutionResearch`  
**Verified interpreter:** `D:\Projects\AirPollutionResearch\.venv\Scripts\python.exe` (Python 3.15.3)

## 1. Project overview

The independent verification reconstructed the data from retained raw World Bank exports, recalculated the descriptive, correlation and regression results, ran the 16-stage master pipeline twice plus an additional repeatability run, and audited scripts, source metadata, figures/tables and manuscript drafts.

The project is computationally well supported for the stated N=200 core sample and N=189 common complete-case regression sample. It is **not unconditional publication-ready**: residual non-normality, influential observations, possible cross-economy dependence, missing covariate data, residual confounding and unresolved provenance details remain.

The phrase “countries/economies” is appropriate. The 200 records are World Bank country/economy records, not 200 verified sovereign countries.

## 2. File inventory

Current inventory: 30 Python scripts, 14 raw-data/metadata files, 2 processed datasets, 29 result files, 9 figures, 15 manuscript documents, and root `README.md`/`requirements.txt`.

- Raw datasets and metadata: present.
- Processed datasets: present and rebuildable from retained local sources.
- Analysis scripts: present.
- Statistical results: present.
- Figures: present, including 9 PNG/PDF files.
- Manuscript documents: present, but remain section drafts and audit documents rather than one complete journal-formatted manuscript.
- Required dependencies: `requirements.txt` is present. It is UTF-16 encoded and pip-readable. It is a 117-package environment snapshot rather than a minimal direct-dependency manifest.
- `pip check`: no broken requirements.
- requirements dry-run: exit 0.

## 3. Script execution audit

All 30 scripts parsed successfully with AST (0 syntax errors).

### Current 16-stage workflow

Observed successfully in the master pipeline:

1. `source_file_inventory.py`
2. `prepare_dataset.py`
3. `merge_gdp.py`
4. `data_quality_audit.py`
5. `independent_data_quality_audit.py`
6. `indicator_metadata_audit_v2.py`
7. `verify_pipeline_consistency.py`
8. `analyse_data.py`
9. `sensitivity_analysis.py`
10. `independent_model_replication.py`
11. `extended_model_diagnostics.py`
12. `final_model_validation.py`
13. `extended_influence_sensitivity.py`
14. `create_research_tables.py`
15. `create_figure1.py`
16. `create_publication_regression_table.py`

All stages completed in both timed runs and in the additional repeatability run.

### Safe scripts executed separately

- `inspect_data.py`: PASS, read-only inspection.
- `inspect_outliers.py`: PASS, read-only lists.
- `verify_source_values.py`: PASS, read-only source-value spot checks.
- `check_dataset_ranges.py`: PASS, read-only range/coverage check.
- `check_pm25_minimum.py`: PASS, read-only three-dataset check.
- `create_indicator_metadata_audit.py`: PASS; compatibility report output, not the pipeline's primary v2 audit.

### Network/download scripts not executed

- `download_gdp.py`
- `download_additional_variables.py`
- `download_indicator_metadata.py`

These can use external services and overwrite raw/metadata files. They were not run, consistent with the request not to execute uncontrolled download steps.

### Legacy, duplicate or exploratory scripts

Not treated as current production workflow:

- `extended_regression.py`
- `regression_analysis.py`
- `regression_diagnostics.py`
- `influence_sensitivity.py`
- `create_indicator_metadata_audit.py` is compatibility metadata tooling rather than the primary v2 audit.
- `extended_model_diagnostics.py`, `final_model_validation.py`, `extended_influence_sensitivity.py` and `independent_model_replication.py` are active diagnostics/production scripts.
- `check_dataset_ranges.py`, `check_pm25_minimum.py`, `inspect_data.py`, `inspect_outliers.py`, `verify_source_values.py` are read-only/verification tools.

The legacy scripts are syntactically valid, but several represent older sample/output paths and duplicate current analyses. They should be clearly labeled or moved to `legacy/` rather than silently presented as current scripts.

## 4. Data integrity results

Independent reconstruction from raw WDI and retained auxiliary files produced:

- 200 records.
- 200 unique country/economy codes.
- 0 duplicate codes.
- 0 missing country codes.
- No unmatched research records in the core/additional merges.
- No reconstructed-versus-saved dataset differences for core and GDP variables or all audited research columns.

Coverage:

| Variable | Available |
|---|---:|
| PM2.5 | 200 |
| Life expectancy | 200 |
| GDP per capita | 196 |
| Health expenditure | 192 |
| Secondary enrolment | 138 |
| Urban population | 200 |

The common extended-model sample has 189 observations and 11 excluded records. All observed GDP values in the 189-case sample are positive.

Verified ranges:

| Variable | Minimum | Economy | Maximum | Economy |
|---|---:|---|---:|---|
| PM2.5 (µg/m³) | 1.846401105 | Greenland | 99.858534096 | Qatar |
| Life expectancy (years) | 31.530 | Central African Republic | 86.151 | Monaco |
| GDP per capita (US$) | 234.310616 | Burundi | 197,142.548551 | Monaco |
| Health expenditure (% GDP) | 2.12712646 | Bangladesh | 22.22294044 | Tuvalu |
| Secondary enrolment (%) | 20.19288 | Chad | 156.63538 | Belgium |
| Urban population (%) | 13.927826745 | Papua New Guinea | 100.000 | Bahrain |

India and the United Kingdom match both saved datasets and retained source values:

- India: PM2.5 53.598149, life expectancy 70.746, GDP per capita 2041.428637, health expenditure 2.952998, urban population 33.813958.
- United Kingdom: PM2.5 10.289071, life expectancy 81.369122, GDP per capita 43361.299804, health expenditure 9.979541, urban population 82.669942.

No differences were found in the reconstructed versus saved core, GDP or independently audited datasets.

## 5. Source provenance results

Verified indicator codes:

- PM2.5: `EN.ATM.PM25.MC.M3`, µg/m³.
- Life expectancy: `SP.DYN.LE00.IN`, years.
- GDP per capita: `NY.GDP.PCAP.CD`, current US$ per person.
- Health expenditure: `SH.XPD.CHEX.GD.ZS`, % of GDP.
- Secondary enrolment: `SE.SEC.ENRR`, gross enrolment ratio (%).
- Urban population: `SP.URB.TOTL.IN.ZS`, % of total population.

The World Bank API `unit` property is blank for the checked records, while retained metadata/names and WDI metadata establish the units above. PM2.5 is population-weighted ambient exposure. Life expectancy is a period-life-expectancy indicator.

The retained PM2.5 and life-expectancy WDI exports record `Last Updated Date = 2026-12-16`. This is not a proven local download date and is not the 2019 observation year. The PM2.5 metadata cites GBD 2023/IHME. The IHME GHDx record covers 1990–2023 and lists publication date 2026-01-23. Its `date accessed` metadata is not the project download date.

SHA-256 checksums are recorded for raw files in `results/source_file_inventory.txt`. The pre-audit manifest records hashes for the original 97 files. The exact local download/request date and historical WDI revision identifier are not independently available.

## 6. Statistical replication results

All three models use N=189 and HC3 robust standard errors.

| Model | PM2.5 coefficient | HC3 SE | p | 95% CI | R² | adjusted R² | AIC |
|---|---:|---:|---:|---:|---:|---:|---:|
| PM2.5 only | -0.139764 | 0.064538 | 0.030341 | [-0.266256, -0.013272] | 0.064810 | 0.059809 | 1314.404 |
| PM2.5 + log GDP | 0.020099 | 0.023499 | 0.392393 | [-0.025959, 0.066157] | 0.675037 | 0.671543 | 1116.623 |
| Extended | 0.009266 | 0.027197 | 0.733314 | [-0.044038, 0.062571] | 0.677418 | 0.670405 | 1119.234 |

The independent recalculation agrees with the established values.

- Full N=200 Pearson r=-0.274919, p=8.16×10⁻⁵.
- Full N=200 Spearman rho=-0.376863, p=3.79×10⁻⁸.
- Common N=189 Pearson r=-0.254578, p=0.000408.
- Common N=189 Spearman rho=-0.357655, p=4.36×10⁻⁷.

The model hierarchy is scientifically justifiable as unadjusted, economic adjustment and extended covariate adjustment, but it was not independently demonstrated that GDP/health/urban variables are appropriately causal or pre-exposure confounders. Results should not be model-selected solely from PM2.5 p-values or R².

## 7. Diagnostic verification

- VIF: PM2.5 1.380; log GDP 2.2658; health expenditure 1.2682; urban 2.0764.
- Breusch–Pagan LM p=0.0850 (F p=0.0848); not proof of homoscedasticity.
- Ramsey RESET p=0.5135; not proof of correct functional form.
- Quadratic PM2.5 term: coefficient -0.001513, HC3 SE 0.001710, p=0.3763.
- Jarque–Bera statistic 940.32, p≈6.49×10⁻²⁰⁵; strong residual non-normality.
- Cook's threshold 4/n=0.021164 flags 8 observations.
- Leverage threshold 2k/n=0.052910 flags 15 observations.
- Durbin–Watson 1.9139 is recorded but not meaningfully interpreted for a cross-section.

Influence sensitivity:

| Sample | PM2.5 coefficient | HC3 SE | p |
|---|---:|---:|---:|
| All 189 | 0.009266 | 0.027197 | 0.733314 |
| Exclude CAF | 0.016276 | 0.026785 | 0.543421 |
| Exclude LSO | 0.017172 | 0.026842 | 0.522339 |
| Exclude NGA | 0.024226 | 0.024668 | 0.326060 |
| Exclude 8 Cook-flagged | 0.039845 | 0.019994 | 0.046273 |

The Cook-flagged result is sensitive and borderline significant, but not a reason to replace or select the full-sample primary model.

## 8. Figure and table verification

Figure 1 PNG/PDF, residual diagnostics and source figure files exist and are non-empty. The publication table's PM2.5 coefficients and CIs match `independent_model_replication.csv`. The Figure 1 caption N=189 and Pearson r=-0.255 are consistent with the common complete-case scatter. PNGs are 300 dpi. PDF Figure 1 is valid. One prior exact repeatability check found some figure/PDF metadata variants; seed and PDF creation-date metadata corrections address random confidence-band and timestamp behavior, but not all byte-for-byte reproducibility across every generated artifact.

## 9. Manuscript consistency

The manuscripts describe the study as cross-sectional, ecological/country/economy-level and observational. Causal language is generally avoided, ecological fallacy and missingness/residual confounding are acknowledged, and influential observations are discussed.

Targeted corruption-token search found no `Â`, `â€“`, replacement-character or malformed directory-tree matches in the manuscript Markdown. The project audit draft remains a collection of reports/drafts rather than a complete journal manuscript.

Areas requiring manuscript/editorial cleanup:

- Ensure no draft still claims diagnostic tests “prove” assumptions.
- Preserve a clear distinction among full-sample descriptive N=200, GDP N=196 and common regression N=189.
- Secondary enrolment: 138/200 in the research sample; an additional-model complete case with all required covariates is 136.
- Refer to World Bank “country/economy records,” not sovereign countries.
- State that HC3 addresses heteroscedasticity in covariance estimation and does not cure misspecification or non-independence.
- Cross-economy dependence/spatial structure should be acknowledged or tested.

## 10. Reproducibility assessment

The two final timed pipeline runs both exited 0 and completed all 16 stages. The additional repeatability run also exited 0 and completed all stages.

In the two timed runs, 31 of 33 mirrored expected outputs were byte-identical and two timestamped audit outputs varied. In the additional consecutive hash check, 29 of 33 mirrored outputs were byte-identical and four differed: source inventory, compatibility metadata audit CSV/report and independent audit report. The differing source is time stamps or timestamp-sensitive audit/metadata serialization; numerical/statistical outputs and core figures should be compared separately. This project should not be described as fully byte-reproducible.

Computational reproduction from retained files is supported. Exact remote acquisition, original API JSON responses and the historical WDI revision are not reproducible from retained provenance.

## 11. Prompt 1 and Prompt 2 scope check

Prompt 1’s combined [project_audit_report.md](project_audit_report.md) covers most requested delivery categories: inventory, script/data/source/statistical/reproducibility/manuscript audits, corrections, limitations, execution, final structure and readiness. It is not a substitute for the separate final report requested in Prompt 2.

Prompt 2 requested an independent, final report covering script-by-script execution, independent reconstruction, source metadata, manuscript and pipeline repeatability. This report fulfills that scope at a summary level. Exact script-level “exec/expected-output/source-modification/obsolete” outcomes are summarized in section 3 rather than a 30-row table.

## 12. Errors corrected

Verified corrections/deliverables include:

- Corrected metadata parser/report generation for PM2.5/life-expectancy bulk export fields.
- Recomputed coverage instead of hard-coded carried-forward values.
- Separated full-sample from complete-case ranges.
- Added GDP positivity validation.
- Added confidence intervals and source-scale notes to publication table.
- Added Jarque–Bera, quadratic PM2.5 sensitivity and joint HC3 adjustment tests.
- Seeded scatter-bootstrap behavior and removed PDF run-time creation-date metadata.
- Expanded and verified master pipeline.
- Added root README and pre-audit hash manifest.
- Added this final report.

## 13. Outstanding issues

1. Exact local download/request date and original API response bodies are missing.
2. Historical WDI revision identifier/database revision is missing.
3. Residuals are strongly non-normal.
4. N=189 estimate is sensitive to influence exclusions.
5. Spatial/regional/cross-economy dependence is not modeled.
6. Complete-case missingness may be systematic.
7. Secondary enrolment is not included in the primary model hierarchy because of coverage.
8. “Requirements.txt” is an environment snapshot rather than a minimal reproducible direct-dependency manifest.
9. Legacy scripts and historical N=196 outputs may be mistaken for current outputs.
10. Manuscripts are section drafts, not a complete journal manuscript.
11. Byte-for-byte repeatability is limited by timestamps/metadata and possibly other serialization; numerical repeatability is stronger.

## 14. Final recommendations

- Add a machine-readable provenance file containing download/request date, URL/parameters, database revision if available, source response hashes and data-vintage statement.
- Mark or move legacy scripts and N=196 outputs under `legacy/`.
- Use a minimal direct-dependency file (or clearly distinguish full environment snapshot from direct requirements).
- Add a final complete manuscript plus reference/formatting pass.
- Consider robust/resampling or multilevel/spatial specifications and report whether conclusions are stable.
- Pre-register or justify model hierarchy scientifically; do not select primary model on p-value or AIC.
- Report missingness and potentially informative missingness explicitly.
- Add data-quality and model tests to an automated test suite.
- Normalize timestamped reports or write run metadata separately if byte repeatability is an objective.

## 15. Final assessment

| Area | Assessment |
|---|---|
| Data integrity | **Verified and complete** for retained files and 200/189 samples; no reconstructed-versus-saved differences found. |
| Statistical reliability | **Verified but limited**: principal results reproduce; residual non-normality and influence sensitivity limit confidence. |
| Research methodology | **Verified but limited**: observational ecological design is clear, but covariate causality, missingness and dependence need deeper treatment. |
| Code quality | **Generally adequate**: pipeline works and scripts parse; legacy duplication and broad requirements are weaknesses. |
| Reproducibility | **Verified for local retained files, limited byte repeatability**: numerical outputs reproduce, timestamps/metadata vary. |
| Manuscript quality | **Substantially developed drafts, not submission-complete**. |
| Publication readiness | **Not unconditional**: promising/audited, but residual and influence issues, provenance gaps and incomplete manuscript integration remain. |

**Exact remaining actions:** provenance acquisition/date/revision, legacy cleanup, minimal dependencies, stronger missingness/dependence/influence analysis, and completion of a journal-formatted manuscript.
