import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "air_pollution_life_expectancy_2019.csv"
)

df = pd.read_csv(DATA_PATH)

print("\n========== 10 HIGHEST PM2.5 EXPOSURES ==========")

print(
    df.sort_values("pm25", ascending=False)[
        ["country", "pm25", "life_expectancy"]
    ].head(10).to_string(index=False)
)

print("\n========== 10 LOWEST LIFE EXPECTANCIES ==========")

print(
    df.sort_values("life_expectancy")[
        ["country", "pm25", "life_expectancy"]
    ].head(10).to_string(index=False)
)

print("\n========== 10 LOWEST PM2.5 EXPOSURES ==========")

print(
    df.sort_values("pm25")[
        ["country", "pm25", "life_expectancy"]
    ].head(10).to_string(index=False)
)