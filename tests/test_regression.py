from pathlib import Path

import numpy as np
import pandas as pd
import pytest
import statsmodels.api as sm


ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def complete_cases():
    df = pd.read_csv(ROOT / "results" / "independent_research_dataset.csv")
    required = [
        "pm25",
        "life_expectancy",
        "gdp_per_capita",
        "health_expenditure_pct_gdp",
        "urban_population_pct",
    ]
    return df.dropna(subset=required).assign(
        log_gdp=lambda frame: np.log(frame["gdp_per_capita"])
    )


def test_core_and_regression_sample_sizes():
    core = pd.read_csv(
        ROOT / "data" / "processed" / "air_pollution_life_expectancy_2019.csv"
    )
    complete = pd.read_csv(
        ROOT / "results" / "independent_research_dataset.csv"
    ).dropna(
        subset=[
            "pm25",
            "life_expectancy",
            "gdp_per_capita",
            "health_expenditure_pct_gdp",
            "urban_population_pct",
        ]
    )

    assert len(core) == 200
    assert len(complete) == 189


@pytest.mark.parametrize(
    ("predictors", "expected"),
    [
        (["pm25"], -0.1398),
        (["pm25", "log_gdp"], 0.0201),
        (
            [
                "pm25",
                "log_gdp",
                "health_expenditure_pct_gdp",
                "urban_population_pct",
            ],
            0.0093,
        ),
    ],
)
def test_pm25_coefficients(complete_cases, predictors, expected):
    model = sm.OLS(
        complete_cases["life_expectancy"],
        sm.add_constant(complete_cases[predictors]),
    ).fit(cov_type="HC3")

    assert model.params["pm25"] == pytest.approx(expected, abs=0.00005)
