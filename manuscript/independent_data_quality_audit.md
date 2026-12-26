# Independent Data Quality Audit

Audit date: 2026-12-26T17:57:29

## Dataset structure

- Main sample: 200 records
- GDP dataset: 200 records
- Additional-variable source: 261 records
- Combined research sample: 200 records

## Missing-data coverage

| Variable                   |   Available |   Missing |   Total |   Coverage_percent |
|:---------------------------|------------:|----------:|--------:|-------------------:|
| pm25                       |         200 |         0 |     200 |                100 |
| life_expectancy            |         200 |         0 |     200 |                100 |
| gdp_per_capita             |         196 |         4 |     200 |                 98 |
| health_expenditure_pct_gdp |         192 |         8 |     200 |                 96 |
| secondary_enrolment        |         138 |        62 |     200 |                 69 |
| urban_population_pct       |         200 |         0 |     200 |                100 |

## Numerical range screening

| Variable                   |   Minimum |     Maximum |   Below_lower_bound |   Above_upper_bound |   Screening_flags |
|:---------------------------|----------:|------------:|--------------------:|--------------------:|------------------:|
| pm25                       |   1.8464  |     99.8585 |                   0 |                   0 |                 0 |
| life_expectancy            |  31.53    |     86.151  |                   0 |                   0 |                 0 |
| gdp_per_capita             | 234.311   | 197143      |                   0 |                   0 |                 0 |
| health_expenditure_pct_gdp |   2.12713 |     22.2229 |                   0 |                   0 |                 0 |
| secondary_enrolment        |  20.1929  |    156.635  |                   0 |                   0 |                 0 |
| urban_population_pct       |  13.9278  |    100      |                   0 |                   0 |                 0 |

## Complete-case samples

- Core sample: 200
- GDP model sample: 196
- Extended model sample: 189

## Methodological notes

Additional variables were merged onto the 200-record research dataset using country_code. Records in the additional-variable source that were not part of the research sample were not added as new observations.

Numerical range checks are screening procedures. Flagged values are not automatically removed and require source verification and substantive assessment.

Coverage figures were calculated directly from the merged dataset. Complete-case samples were calculated using non-missing values in the specified model variables.
