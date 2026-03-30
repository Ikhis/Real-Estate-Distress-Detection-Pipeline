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