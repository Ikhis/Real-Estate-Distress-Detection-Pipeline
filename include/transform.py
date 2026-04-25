"""
Azure Blob Storage Transformation Script

This script reads cleaned NYC 311 complaint data from the Bronze layer in
Azure Blob Storage, applies lightweight transformations using Polars, and
writes the refined dataset to the Silver layer in Parquet format.

Key operations performed:
- Load Azure Storage credentials from environment variables
- Read CSV data lazily from Azure Blob Storage
- Standardize column names to snake_case
- Drop unnecessary columns from the dataset
- Write transformed data as a compressed Parquet file to Azure Blob Storage

Output:
- A cleaned Parquet file stored in the Silver container

Note:
- The transform() function is designed to be called by an Airflow DAG task.
- Commented sections are retained as development history and alternative
  transformation approaches.
"""

import polars as pl
import os
from dotenv import load_dotenv

load_dotenv()

storage_options = {
    "account_name": "urbanlogicstorage2026",
    "account_key": os.getenv("ACCOUNT_KEY"),
}

def transform():
    """
    Transform cleaned CSV data from Azure Blob Storage and write it to Parquet.

    Reads the cleaned Urban Logic dataset from the Bronze container, renames
    columns to a standardized lowercase underscore format, removes selected
    columns that are not required for downstream analysis, and writes the
    resulting dataset to the Silver container as a Snappy-compressed Parquet file.

    Returns:
        None
    """

    source_uri = "az://bronze/urban_logic_requests_clean.csv"
    target_uri = "az://silver/urban_logic_requests_clean.parquet"

    # Read CSV lazily from Azure Blob
    lf = pl.scan_csv(source_uri, storage_options=storage_options)

    cols_to_remove = [
        "incident_zip",
        "intersection_street_1",
        "intersection_street_2",
        "x_coordinate_state_plane",
        "y_coordinate_state_plane",
        "cross_street_1",
        "cross_street_2",
    ]

    # Rename columns to snake_case
    lf = lf.rename(lambda col: col.lower().replace(" ", "_"))

    # Drop unnecessary columns
    lf = lf.drop(cols_to_remove)

    # Write transformed data to parquet in silver container
    lf.sink_parquet(
        target_uri,
        storage_options=storage_options,
        compression="snappy"
    )