"""
Azure Blob Storage Upload Script

This script uploads a cleaned dataset from the local file system to the
Bronze container in Azure Blob Storage.

Key operations performed:
- Load Azure credentials from environment variables
- Resolve project file paths dynamically
- Establish connection to Azure Blob Storage
- Upload large files efficiently using parallel chunking
- Handle upload errors gracefully

Output:
- CSV file uploaded to Azure Blob Storage (Bronze layer)

Note:
- Designed to be triggered programmatically (e.g., from an Airflow task)
- Uses overwrite mode to replace existing files
"""

import os
from azure.storage.blob import BlobServiceClient
from dotenv import load_dotenv
from pathlib import Path

location = Path(__file__).resolve().parent
project_root = location.parent

load_dotenv()

# 1. Configuration - Get these from your Terraform outputs or Azure Portal
ACCOUNT_KEY = os.getenv('ACCOUNT_KEY')
ACCOUNT_NAME = 'urbanlogicstorage2026'
CONTAINER_NAME = "bronze"
LOCAL_FILE_PATH = project_root / "urban_logic_requests_clean.csv"

BLOB_NAME = "urban_logic_requests_clean.csv"


def upload_huge_file():
    """
    Upload a large CSV file to Azure Blob Storage.

    This function connects to Azure Blob Storage using account credentials,
    reads a local CSV file, and uploads it to the specified container using
    parallel upload for improved performance.

    Key features:
    - Uses BlobServiceClient for authentication and connection
    - Supports large file uploads with chunked parallelism
    - Overwrites existing blobs if present
    - Handles exceptions and logs failures

    Returns:
        None
    """
    try:
        blob_service_client = BlobServiceClient(
            account_url=f"https://{ACCOUNT_NAME}.blob.core.windows.net",
            credential=ACCOUNT_KEY
        )
       
        blob_client = blob_service_client.get_blob_client(container=CONTAINER_NAME, blob=BLOB_NAME)

        print(f" Starting upload: {LOCAL_FILE_PATH}...")

        with open(LOCAL_FILE_PATH, "rb") as data:
            blob_client.upload_blob(
                data,
                overwrite=True,
                # Adjust max_concurrency for even more speed 
                # (uses multiple threads to upload chunks)
                max_concurrency=4 
            )

        print(f"Upload complete! File is now in container: {CONTAINER_NAME}")

    except Exception as e:
        print(f"Failed to upload: {e}")

# if __name__ == "__main__":
#     upload_huge_file()