# PM2.5 and Life Expectancy Research (2019)

A cross-sectional, observational analysis of the association between ambient PM2.5 exposure and life expectancy across World Bank countries and economies in 2019.

The dataset has 200 records. These are countries and economies, not 200 sovereign countries. The results are associations, not causal effects.

## Key results

Outcome: life expectancy (years). All three OLS models use the same 189 complete cases, with HC3 robust standard errors.

| Model | Predictors | PM2.5 coefficient (95% CI) | R² |
|---|---|---|---|
| 1 | PM2.5 | -0.1398 (-0.2663, -0.0133) | 0.065 |
| 2 | PM2.5, log GDP per capita | 0.0201 (-0.0260, 0.0662) | 0.675 |
| 3 | Model 2 + health expenditure, urban population | 0.0093 (-0.0440, 0.0626) | 0.677 |

The negative association in Model 1 is not present after adjusting for GDP per capita.

## Getting started

You need Git and Python 3.

```bash
git clone https://github.com/SiddharthChitrala/AirPollutionResearch.git
cd AirPollutionResearch
```

Create and activate a virtual environment.

Windows (PowerShell):

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## Reproduce the analysis

```bash
python -m pip install -r requirements.txt
python src/run_research_pipeline.py
python src/build_complete_deliverables.py
pytest
```

- `run_research_pipeline.py` rebuilds the processed datasets from the retained raw files, runs the audits, models and diagnostics, and creates the tables and figures. It overwrites earlier outputs but does not download or change raw data.
- `build_complete_deliverables.py` creates the files in `deliverables/`.
- `pytest` checks the sample sizes and the PM2.5 coefficients.

## Data

The data are World Development Indicators (World Bank) for 2019.

| Variable | Unit |
|---|---|
| PM2.5 exposure | µg/m³ |
| Life expectancy | years |
| GDP per capita | current US$ |
| Health expenditure | % of GDP |
| Urban population | % of total population |

Secondary school enrolment is available for only 138 of the 200 records, so it is not part of the main models.

## Project structure

| Path | Contents |
|---|---|
| [`data/raw/`](data/raw/) | WDI exports, source metadata and 2019 indicator files |
| [`data/processed/`](data/processed/) | Derived research datasets |
| [`src/`](src/) | Preparation, audit, analysis and figure scripts |
| [`tests/`](tests/) | Regression tests |
| [`results/`](results/) | Result tables and audit records |
| [`figures/`](figures/) | Generated figures |
| [`manuscript/`](manuscript/) | Manuscript drafts and provenance notes |
| [`deliverables/`](deliverables/) | Consolidated Markdown, notebook and LaTeX files |
| [`legacy/`](legacy/) | Superseded scripts and outputs |

## Provenance and limitations

- The PM2.5 metadata cites Global Burden of Disease Study 2023 estimates published by IHME.
- The original download date and WDI revision identifier are not available. The analysis can be reproduced from the files in this repository, but the original download cannot.
- The scripts `src/download_*.py` use the network and can overwrite raw files. They are not part of the pipeline.
- The audit reports in `manuscript/` are dated records and may not reflect later fixes.

See [data provenance](manuscript/data_provenance.md) and the [indicator metadata audit](manuscript/indicator_metadata_audit_v2.md) for details.

## Preprint

Chitrala, S. S. K. (2026). *Ambient fine particulate matter and life expectancy across 200 countries and economies in 2019: a cross-sectional ecological study*. Zenodo. https://doi.org/10.5281/zenodo.25667094

This preprint has not been peer reviewed.
