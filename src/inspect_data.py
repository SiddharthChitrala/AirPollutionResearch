
import pandas as pd
from pathlib import Path

# Project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_DIR / "data" / "raw"

# Dataset paths
pm25_path = RAW_DIR / "pm25_worldbank.csv"
life_path = RAW_DIR / "life_expectancy_worldbank.csv"

# Read World Bank CSV files
pm25 = pd.read_csv(pm25_path, skiprows=4)
life = pd.read_csv(life_path, skiprows=4)

# Inspect PM2.5
print("\n========== PM2.5 DATASET ==========")
print("Shape:", pm25.shape)
print("\nColumns:")
print(pm25.columns.tolist())
print("\nFirst five rows:")
print(pm25.head().to_string())

# Inspect life expectancy
print("\n========== LIFE EXPECTANCY DATASET ==========")
print("Shape:", life.shape)
print("\nColumns:")
print(life.columns.tolist())
print("\nFirst five rows:")
print(life.head().to_string())

# Check whether 2019 exists
print("\n========== 2019 CHECK ==========")
print("2019 in PM2.5:", "2019" in pm25.columns)
print("2019 in life expectancy:", "2019" in life.columns)
