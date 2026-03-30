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