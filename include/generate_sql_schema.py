"""
Schema Generation Script for PostgreSQL

This script reads a sample of the Urban Logic dataset and automatically
generates a PostgreSQL CREATE TABLE statement based on the inferred
data types from the CSV file.

Key operations performed:
- Load a subset of the dataset to infer schema
- Map pandas data types to PostgreSQL-compatible types
- Dynamically generate SQL column definitions
- Output a CREATE TABLE statement for use in database setup

Note:
- Only the first few rows are sampled (nrows=5) for type inference
- Unmapped or unknown data types default to TEXT
- The generated SQL may require manual adjustments for production use
"""

import pandas as pd

# Load CSV
df = pd.read_csv("urban_logic_request.csv", nrows=5)

# Convert pandas datatypes to PostgreSQL types
type_mapping = {
    "int64": "BIGINT",
    "float64": "DOUBLE PRECISION",
    "object": "TEXT",
    "bool": "BOOLEAN"
}

print("CREATE TABLE gold.urban_logic_requests (")

for col, dtype in df.dtypes.items():
    pg_type = type_mapping.get(str(dtype), "TEXT")
    print(f"    {col} {pg_type},")

print(");")