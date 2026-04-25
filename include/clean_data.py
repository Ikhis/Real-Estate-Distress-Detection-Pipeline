"""
Data Cleaning Script for Urban Logic Dataset

This script reads raw NYC 311 complaint data from a CSV file,
standardizes column names, aligns them with the PostgreSQL schema,
and exports a cleaned version of the dataset.

Key operations performed:
- Normalize column names (strip, lowercase, replace spaces with underscores)
- Rename specific columns to match database schema
- Export cleaned data to a new CSV file with safe quoting

Output:
- A cleaned CSV file ready for ingestion into downstream systems
"""

import pandas as pd
import csv

df = pd.read_csv("urban_logic_requests.csv", low_memory=False)

# Standardize column names
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

# Rename columns to match PostgreSQL
column_mapping = {
    "problem_(formerly_complaint_type)": "complaint_type",
    "problem_detail_(formerly_descriptor)": "descriptor",
    "x_coordinate_(state_plane)": "x_coordinate_state_plane",
    "y_coordinate_(state_plane)": "y_coordinate_state_plane"
}

df.rename(columns=column_mapping, inplace=True)

# Export clean CSV safely
df.to_csv(
    "urban_logic_requests_clean.csv",
    index=False,
    encoding="utf-8",
    quoting=csv.QUOTE_ALL
)

print("Columns:", len(df.columns))
print(df.columns.tolist())