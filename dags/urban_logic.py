"""
Airflow DAG: Urban Logic Data Pipeline

This DAG orchestrates an end-to-end data pipeline for ingesting, transforming,
and loading NYC 311 complaint data into a PostgreSQL database.

Workflow:
1. Extract data from API and upload to Azure Blob Storage.
2. Transform and clean the dataset.
3. Create or update PostgreSQL schema and table.
4. Trigger Azure Data Factory pipeline to load data into the database.

Technologies:
- Apache Airflow for orchestration
- Azure Data Factory for data movement
- PostgreSQL for structured storage
- Python for data ingestion and transformation
"""

from datetime import datetime, timedelta

from airflow import DAG
from airflow.sdk import task
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator
from airflow.providers.microsoft.azure.operators.data_factory import (
    AzureDataFactoryRunPipelineOperator
)

from include.transform import transform
from include.upload_raw_data import upload_huge_file


default_args = {
    'owner': 'Ikhiloya',
    'depends_on_past': False,
    'start_date': datetime(2026, 3, 11),
    'retries': 1,
    'retry_delay': timedelta(minutes=1),
    'schedule_interval': '@hourly',
    "azure_data_factory_conn_id": "azure_data_factory",
    "factory_name": "urbanlogic",
    "resource_group_name": "urbanrg"  
}


@task()
def extract_data_from_api():
  """
  Extracts raw data from an external API and uploads it to Azure Blob Storage.

  This task calls the upload_huge_file() function, which handles:
  - Fetching data from the API
  - Uploading the raw dataset to the Bronze layer in Azure storage

  Returns:
      Any: API response or metadata returned from the upload process.
  """
  api_response = upload_huge_file()
  return api_response


@task()
def transform_data():
  """
  Transforms and cleans the raw dataset.

  This task calls the transform() function, which performs:
  - Data cleaning and preprocessing
  - Column standardization (e.g., snake_case)
  - Removal of unnecessary fields
  - Writing transformed data to the Silver layer

  Returns:
      Any: Result or metadata from the transformation process.
  """
  clean_data = transform()
  return clean_data


with DAG(
    dag_id='urban_logic', 
    catchup=False, 
    default_args=default_args
) as dag: 
  """
  Main DAG definition for the Urban Logic data pipeline.

  This DAG coordinates the full workflow:
  extraction → transformation → database setup → data movement via ADF.
  """

  create_db_table = SQLExecuteQueryOperator(
    """
    Executes SQL script to create the PostgreSQL schema and table.

    The SQL file defines:
    - Schema creation (if not exists)
    - Table structure for storing processed data
    """,
    sql="sql/urban_logic.sql",
    task_id="create_urban_logic_table",
    conn_id="postgres_conn"
  )
  
  data_factory = AzureDataFactoryRunPipelineOperator(
    """
    Triggers Azure Data Factory pipeline execution.

    This pipeline moves transformed data from Azure Blob Storage
    into the PostgreSQL database (Gold layer).
    """,
    task_id="run_data_factory",
    pipeline_name="urban_logic_factory",
  )

  (
    extract_data_from_api()
    >> transform_data()
    >> create_db_table
    >> data_factory
  )