"""
Raw Data Ingestion to Azure Data Lake

This module handles the ingestion of raw NYC 311 complaint data
from an API and uploads it to Azure Blob Storage (Bronze layer).

Key operations performed:
- Fetch data from API using api_connect()
- Convert JSON response to pandas DataFrame
- Serialize DataFrame to CSV format
- Upload CSV data to Azure Blob Storage

Output:
- Raw dataset stored in Azure Blob Storage (Bronze container)

Note:
- Uses environment variable for Azure account authentication
- Designed as an entry-point script for ingestion workflows
"""

import pandas as pd
from api_connect import api_connect
from azure.storage.blob import BlobServiceClient
import os


def raw_file_to_data_lake(data):
  """
  Convert API response data to CSV and upload to Azure Blob Storage.

  This function takes raw JSON data, converts it into a pandas DataFrame,
  serializes it into CSV format, and uploads it to a specified Azure
  Blob Storage container.

  Args:
      data (list): API response containing complaint records.

  Returns:
      None
  """

  data_df = pd.DataFrame(data)

  # Define your Azure Blob Storage account details
  ACCOUNT_KEY = os.getenv('ACCOUNT_KEY')
  container_name = 'bronze'
  blob_name = 'urban_logic_requests.csv'
  ACCOUNT_NAME = 'urbanlogicstorage2026'

  # Convert your pandas dataframe to a CSV string
  parquet = data_df.to_csv(index=False)

  blob_service_client = BlobServiceClient(
            account_url=f"https://{ACCOUNT_NAME}.blob.core.windows.net",
            credential=ACCOUNT_KEY
        )
       
  # Upload the bytes object to Azure Blob Storage
  blob_client = blob_service_client.get_blob_client(container=container_name, blob=blob_name)
  blob_client.upload_blob(parquet, overwrite=True)
  print('upload to storage account successful')


api_response = api_connect()

raw_file_to_data_lake(api_response)