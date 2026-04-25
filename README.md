# Real Estate Distress Detection Pipeline

## Background Story

Urban Logic Trust (ULT) is a real estate investment firm focused on identifying value-add multi-family residential buildings in New York City.

The NYC real estate market is highly competitive. Once a property appears on public listing platforms such as LoopNet or Zillow, competition increases and potential profit margins are reduced. To maintain a competitive edge, ULT needs a proactive way to identify distressed properties before they reach the open market.

The Real Estate Distress Detection Pipeline uses NYC 311 complaint data as an early signal of building distress. Complaints related to issues such as heat, hot water, plumbing, and unresolved maintenance problems can indicate poor property management, financial pressure, or a landlord who may be motivated to sell.


## Overview

This project implements an end-to-end cloud data engineering pipeline using Azure, Terraform, Apache Airflow, Azure Data Factory, Python, and PostgreSQL.

The pipeline ingests NYC 311 complaint data, stores raw data in Azure Blob Storage, transforms and standardizes the dataset, moves cleaned data into Azure PostgreSQL using Azure Data Factory, and orchestrates the workflow with Apache Airflow.

The final output is a structured dataset that analysts can use to build Power BI dashboards, calculate distress scores, identify complaint hotspots, and generate a prioritized property “Hit List” for acquisition teams.


## Technologies Used

* **Git** – Version control and repository management
* **GitHub** – Remote repository hosting and collaboration
* **Python** – API integration, data extraction, data cleaning, and upload logic
* **Pandas / Polars** – Data processing and transformation
* **Terraform** – Infrastructure as Code for provisioning Azure services
* **Microsoft Azure** – Cloud platform for infrastructure and data services
* **Azure Resource Group** – Logical container for Azure resources
* **Azure Storage Account** – Cloud storage service
* **Azure Blob Storage** – Stores raw and cleaned data using Bronze and Silver layers
* **Azure Data Factory** – Data movement pipeline from Blob Storage to PostgreSQL
* **Azure Database for PostgreSQL Flexible Server** – Structured data storage
* **Microsoft Entra ID** – Service Principal creation and authentication
* **Azure RBAC** – Role-based access control for secure pipeline execution
* **Apache Airflow** – Workflow orchestration
* **Astronomer CLI** – Local Airflow development environment
* **Docker** – Containerized Airflow environment
* **pgAdmin** – PostgreSQL database management
* **Power BI** – Downstream reporting and visualization layer


---

## Business Objective

The objective of this project is to help Urban Logic Trust identify distressed multi-family residential properties before they appear on the open market.

The pipeline supports the following business goals:

* Identify buildings with repeated 311 complaints
* Detect patterns of chronic mismanagement
* Prioritize buildings with heat, hot water, and plumbing complaints
* Support the creation of a distress score
* Generate a top 5–10 property hit list for acquisition teams
* Enable Power BI dashboards for geospatial and operational analysis


---

## Data Pipeline Architecture
![Data Pipeline Architecture](./image/Urban_Logic.drawio.svg)
---

## Prerequisites

Verify installations using:

```bash
git --version
python --version
terraform --version
az version
docker --version
astro version
```

Create a Python virtual environment to isolate dependencies:

```bash
python -m venv venv
```

Activate the environment:

```bash
source venv/Scripts/activate
```

Install project dependencies

pip install -r requirements.txt
---
## Environment Setup and Version Control

### Git Initialization (Local Version Control)

Instead of cloning an existing repository, this project was created locally and version control was initialized using Git.

Steps performed:

```bash
git init
git add .
git commit -m "Initial commit"
```

This initializes a local Git repository to track code changes throughout development.

### GitHub Remote Repository

After initializing Git locally, a remote GitHub repository was created and linked to the project for backup and collaboration.

```bash
git remote add origin <repository-url>
git branch -M main
git push -u origin main
```

Large datasets such as CSV and Parquet files are excluded from GitHub and stored in Azure Blob Storage.
---

## Terraform and Azure Infrastructure Setup

Terraform was used to provision the Azure infrastructure required for the pipeline.

### Azure Authentication

Azure CLI was used to authenticate Terraform with Azure:
```bash
az login --use-device-code
```
If tenant-specific authentication is required:

```bash
az login --tenant <tenant-id>
```

Verify the active Azure account:

```bash
az account show
az group list --output table
```

### Terraform Initialization

Navigate to the Terraform folder:

```bash
cd terraform
```

Initialize Terraform:

```bash
terraform init
```

Validate the configuration:

```bash
terraform validate
```

Preview the infrastructure plan:

```bash
terraform plan
```

Apply the infrastructure:

```bash
terraform apply
```


**Terraform Initialized Successfully**![image here](./image/Terraform_initialized_successfully.png)
---

### Azure Resources Provisioned

Terraform provisions the following Azure resources:

* Azure Resource Group
* Azure Storage Account
* Bronze Blob Storage Container
* Silver Blob Storage Container
* Azure PostgreSQL Flexible Server
* PostgreSQL Database
* Azure Data Factory
* Azure Data Factory Linked Service for Blob Storage

**Resource Group and Azure Storage Account Creation**![image here](./image/resource_group_and_storage_account_created.png)
---

**Azure Resource Group Created**![image here](./image/resource_group_creation_verified.png)
---

**Azure Infrastructure Provisioned Successfully**![image here](./image/infastructures_provisioned_successfully.png)
---

## Storage Layer

Azure Blob Storage is used as the landing and staging area for the data.

* Bronze Layer: The Bronze layer stores raw NYC 311 data.
* Silver Layer: The Silver layer stores cleaned and transformed data.

**Azure Blob Storage Created**![image here](./image/storage_account_successfully_created.png)
---

## Environment Variables

Sensitive credentials are stored locally in a .env file

Example .env structure:

ACCOUNT_KEY=your_azure_storage_account_key
CONN_STRING=your_azure_storage_connection_string

AZURE_TENANT_ID=your_tenant_id
AZURE_SUBSCRIPTION_ID=your_subscription_id
AZURE_CLIENT_ID=your_client_id
AZURE_CLIENT_SECRET=your_client_secret

POSTGRES_HOST=your_postgres_server_endpoint
POSTGRES_DB=your_database_name
POSTGRES_USER=your_username
POSTGRES_PASSWORD=your_password
POSTGRES_PORT=5432

**The .env file is excluded from GitHub using .gitignore**

---

## Data Extraction Activities

NYC 311 complaint data was collected from NYC Open Data. The dataset was filtered using a date range:

```bash
September 1, 2025 to February 23, 2026
```

The data was downloaded as CSV and moved into the project folder.

Python scripts were also created to support programmatic extraction from the data source.

Example files:

```bash
include/api_connect.py
include/upload_raw_data.py
```
---

## Loading Raw Data to Azure Blob Storage

The raw dataset is uploaded into Azure Blob Storage using Python.

Run the upload script:

```bash
python include/upload_raw_data.py
```

This uploads the file to the configured Blob container.

The script uses:

* Azure Storage Account name
* Azure Storage Account key
* Blob container name
* Local file path
* Blob file name

**Loading Raw Data**![image here](./image/Raw_data_upload_successful.png)
---

**Raw Data in Bronze**![image here](./image/Raw_data_in_Bronze.png)
---

## Data Cleaning and Transformation

A transformation script was created to clean and standardize the dataset before loading it into PostgreSQL.

Example file:

include/transform.py

Transformation activities include:

* Converting column names to snake_case
* Removing spaces and problematic characters from column names
* Aligning source columns with PostgreSQL table schema
* Handling invalid or missing values
* Preparing clean data for downstream loading

This step was necessary because raw CSV column names such as Unique Key, Created Date, Problem (formerly Complaint Type), X Coordinate (State Plane) needed to be transformed into database-friendly names such as:

* unique_key
* created_date
* complaint_type
* x_coordinate_state_plane

**Sample of Raw Data**![image here](./image/Sample_of_raw_data.png)
---

## PostgreSQL Database Setup

Azure Database for PostgreSQL Flexible Server is used as the structured data storage layer.

### pgAdmin Connection

pgAdmin was used to connect to the PostgreSQL server.

Connection details:

* **Host:** Azure PostgreSQL endpoint
* **Port:** 5432
* **Database:** configured database name
* **Username:** database admin username
* **Password:** database password

### Schema and Table Creation

A gold schema was created to store analytics-ready data.

CREATE SCHEMA IF NOT EXISTS gold;

Example table:

```sql
CREATE TABLE IF NOT EXISTS gold.urban_logic_requests (
    unique_key BIGINT,
    created_date TEXT,
    closed_date TEXT,
    agency TEXT,
    agency_name TEXT
);
```
Validate loaded data:

```sql
SELECT *
FROM gold.urban_logic_requests;
```

## Azure Data Factory Pipeline

Azure Data Factory was used to move cleaned data from Azure Blob Storage into Azure PostgreSQL.

### Linked Services

Two linked services were configured:

| Linked Service       | Purpose                        |
|---------------------|-------------------------------|
| Azure Blob Storage  | Source data connection        |
| Azure PostgreSQL    | Destination database connection |

**Linked Services in Azure Data Factory**![image here](./image/Linked_service_created.png)
---

### Datasets

Two datasets were created:

| Dataset               | Description                                |
|----------------------|--------------------------------------------|
| CSV / Parquet Dataset| Source dataset in Azure Blob Storage       |
| PostgreSQL Dataset   | Destination table in PostgreSQL            |

**Dataset in Data Factory**![image here](./image/dataset_in_data_factory.png)
---

### Copy Data Activity

A Copy Data activity was configured to move data from Blob Storage into PostgreSQL.

**Source:**  
Azure Blob Storage  

**Copy Data Activity Source Setup**![image here](./image/Pipeline_setup_1.png)
---

**Sink:**  
Azure PostgreSQL table  

A pre-copy script was used to clear existing data before loading fresh records:

```sql
TRUNCATE TABLE gold.urban_logic_requests;
```
**Copy Data Activity Sink Setup**![image here](./image/Pipeline_setup_2.png)
---

### Running the Azure Data Factory Pipeline Manually

Pipeline execution steps:

* Open Azure Data Factory
* Go to Author
* Open the pipeline
* Validate the pipeline
* Trigger the pipeline
* Monitor execution
* Confirm success
* Validate records in PostgreSQL using pgAdmin

**Pipeline Execution Successful**![image here](./image/pipeline_setup_successful.png)
---

**Data Successfully Loaded to Azure Postgres Database**![image here](./image/Data_Successfully_loaded_to_Azure_Postgres_database.png)
---

## Apache Airflow Setup

### Astronomer Setup

Initialize the Astro project:

```bash
astro dev init
```

Start the local Airflow environment:

```bash
astro dev start
```
Airflow UI:

http://localhost:8080

---

### Airflow Providers

The following Airflow providers were installed:

* apache-airflow-providers-postgres
* apache-airflow-providers-microsoft-azure

They allow Airflow to connect to:

* PostgreSQL
* Azure Data Factory
---

### Airflow DAG

The DAG defines the pipeline workflow and task dependencies.

Example DAG Flow:

```text
extract_data_from_api
        ↓
transform_data
        ↓
create_urban_logic_table
        ↓
run_data_factory
```

Airflow Tasks include:

* Extract data from API
* Transform and standardize dataset
* Create PostgreSQL schema and table
* Trigger Azure Data Factory pipeline
---

### Airflow Connections

Connections were configured in the Airflow UI under:

```text
Admin → Connections
```
---

### Azure Data Factory Connection

Required fields include:

* Tenant ID
* Subscription ID
* Client ID
* Client Secret
* Resource Group Name
* Factory Name
---

### PostgreSQL Connection

Required fields include:

* Host
* Database
* Login
* Password
* Port
---

### Azure RBAC Setup

To allow Airflow to trigger Azure Data Factory pipelines, a Service Principal was created in Microsoft Entra ID.

The Service Principal was assigned the following role:

* Data Factory Contributor

* This role was assigned at the Azure Data Factory resource scope.

* This resolved authorization errors when Airflow attempted to trigger the Data Factory pipeline.
---

### Running the Full Pipeline

Start Airflow:

```bash
astro dev start
```

Open the Airflow UI:

http://localhost:8080

Run the DAG:

* Open the DAG list
* Select the urban_logic DAG
* Toggle the DAG on
* Click Trigger
* Monitor task status in Graph View

Green tasks indicate success. Red tasks indicate failure.

**DAG Running**![image here](./image/DAG_running.png)
---

**DAG Failed**![image here](./image/DAG_fail.png)
---

To rerun a failed task:

1. Click the failed task
2. Select Task Instance
3. Clear task instance
4. Rerun failed task

**DAG Successful**![image here](./image/DAG_run_successful.png)
---

## Common Issues and Fixes

### Azure CLI Login Issues

If az login --use-device-code fails, use tenant-specific login:

az login --tenant <tenant-id>
---

### Terraform State Issues

Terraform may become disconnected from Azure resources if resources are manually deleted or state files are removed.

Fix:

* Confirm resources in Azure Portal
* Use terraform state list
* Clean up mismatched resources
* Recreate infrastructure through Terraform

### Storage Authentication Failure

1. Error: Server failed to authenticate the request

Fix:

* Verify Azure Storage Account key
* Ensure .env is loading correctly
* Remove quotes from environment variable values
* Regenerate and copy the correct account key

2. Blob Not Found Error: 404 Blob Not Found

Fix:

* Confirm the correct container name
* Confirm the exact file name
* Ensure ADF dataset points to the correct container and path
* Column Mismatch Error

3. Error: DelimitedTextMoreColumnsThanDefined

Fix:

* Clean the CSV file
* Use consistent delimiters and quote characters
* Re-import schema in Azure Data Factory
* Ensure source and destination schemas match

4. Type Conversion Error: TypeConversionFailure

Fix:

* Convert problematic numeric columns to text where needed
* Handle empty strings and null values before loading
* Adjust PostgreSQL column types

### Airflow DAG Not Appearing

Fix:

* Check DAG import errors
* Ensure DAG file is inside the dags/ folder
* Move executable logic into functions
* Fix undefined variables
* Restart Airflow with:
``` bash
astro dev restart
```

### Airflow Dependency Build Error

If astro dev start fails due to dependency conflicts:

* Check requirements.txt
* Remove invalid package versions
* Rebuild Docker image
* astro dev start --build

### Azure Authorization Error

Error: AuthorizationFailed

Fix:

* Locate the Service Principal in Microsoft Entra ID
* Assign Data Factory Contributor role
* Confirm active subscription using:
```bash
az account show
```
* Set subscription if needed:

```bash
az account set --subscription <subscription-id>
```


