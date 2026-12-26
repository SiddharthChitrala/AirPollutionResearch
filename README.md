# PM2.5 and Life Expectancy Research (2019)

This repository contains a cross-sectional, observational analysis of the country/economy-level association between ambient PM2.5 exposure and life expectancy in 2019. The 200 records are World Bank country/economy observations and should not be described as 200 sovereign countries. Associations are not causal effects.

## Reproduce from retained local files

### Windows
```powershell
py -3.15 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python src\run_research_pipeline.py
python src\build_complete_deliverables.py
pytest
```

### Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python src/run_research_pipeline.py
python src/build_complete_deliverables.py
pytest
```

The build command is `python src/build_complete_deliverables.py`. The pipeline rebuilds the processed core and GDP datasets from the retained local files, then runs data-quality and metadata audits, consistency checks, descriptive/correlation analyses, common-sample regression models, diagnostics, sensitivity analyses, tables and figures. It does not download or overwrite raw files. It checks that required outputs exist and are non-empty.

The three reported OLS models use a common complete-case sample (N = 189). PM2.5 is measured in µg/m³, life expectancy in years, GDP per capita in current US dollars per person, health expenditure as % GDP, and urban population as % of the total population. Secondary enrolment coverage is 138/200, so it is not included in the main model hierarchy; only 136 records are complete for a model requiring it alongside all other covariates.

## Project map

- [`data/raw/`](data/raw/): retained WDI exports, source metadata and 2019 indicator files.
- [`data/processed/`](data/processed/): derived core and GDP-merged research datasets.
- [`src/`](src/): preparation, audit, analysis, validation and figure/table scripts.
- [`results/`](results/): machine-readable results and audit records.
- [`figures/`](figures/): generated exploratory and publication figures.
- [`manuscript/`](manuscript/): methods, results, provenance and other manuscript drafts.
- [`deliverables/`](deliverables/): consolidated Markdown, notebook and LaTeX deliverables.
- [`legacy/`](legacy/): retained superseded scripts and outputs.

## Provenance and limitations

The PM2.5 WDI metadata cites Global Burden of Disease Study 2023 estimates published by IHME. See [`manuscript/data_provenance.md`](manuscript/data_provenance.md) and [`manuscript/indicator_metadata_audit_v2.md`](manuscript/indicator_metadata_audit_v2.md) for source definitions, update/vintage distinctions, coverage and citations. The exact local download date and historical WDI revision identifier are not available. Reproduction is therefore supported from retained local files, but the original remote download event is not.

Historical audit context is documented in [`manuscript/project_audit_report.md`](manuscript/project_audit_report.md) and [`manuscript/final_project_verification_report.md`](manuscript/final_project_verification_report.md); both are dated reports and are not the current status after later fixes. The pre-audit SHA-256 manifest is [`results/pre_audit_sha256.csv`](results/pre_audit_sha256.csv).

The scripts [`src/download_gdp.py`](src/download_gdp.py), [`src/download_additional_variables.py`](src/download_additional_variables.py) and [`src/download_indicator_metadata.py`](src/download_indicator_metadata.py) use the network and can overwrite local raw files; they are intentionally excluded from the reproducible local pipeline.
## Preprint

Chitrala, S. S. K. (2026). *Ambient fine particulate matter and life expectancy across 200 countries and economies in 2019: a cross-sectional ecological study*. Zenodo. https://doi.org/10.5281/zenodo.25667094

This preprint has not been peer reviewed.
