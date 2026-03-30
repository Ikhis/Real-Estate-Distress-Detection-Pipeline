import polars as pl
import os
from dotenv import load_dotenv

load_dotenv()

storage_options = {
    "account_name": "urbanlogicstorage2026",
    "account_key": os.getenv("ACCOUNT_KEY"),
}

def transform():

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

# if __name__ == "__main__":
#     transform()
    
# print(f'data loaded to {target_uri}')


# import polars as pl
# import os
# from dotenv import load_dotenv

# load_dotenv()

# storage_options = {
#     "account_name": "urbanstorageacct",
#     "account_key": os.getenv('ACCOUNT_KEY'), 
# }

# # storage_options = {
# #     "AZURE_STORAGE_ACCOUNT_NAME": "urbanstorageacct",
# #     "AZURE_STORAGE_ACCOUNT_KEY": os.getenv('ACCOUNT_KEY')
# # }

# def transform():
#     source_uri = "az://bronze/urban_logic_requests.csv"
#     target_uri = 'az://silver/urban_logic_requests.parquet'

#     df = pl.scan_csv(source_uri, storage_options=storage_options)

#     column_mapping = {
#         "Created Date": "created_date",
#         "Closed Date": "closed_date",
#         "Problem (formerly Complaint Type)": "problem",
#         "Problem Detail (formerly Descriptor)": "problem_detail",
#         "Location Type": "location_type",
#         "Incident Address": "incident_address",
#         "City": "city",
#         "Borough": "borough",
#         "Latitude": "latitude",
#         "Longitude": "longitude"
#     }

#     # Select and rename in one step
#     df_refined = df.select([
#         pl.col(old).alias(new) for old, new in column_mapping.items()
#     ])

   

#     # cleaned_lf = selected_df.rename(lambda col: col.lower().replace(" ", "_"))

#     df_refined.sink_parquet(
#             target_uri, 
#             storage_options=storage_options,
#             compression="snappy"
#         )

#     print(f'data loaded to {target_uri}')