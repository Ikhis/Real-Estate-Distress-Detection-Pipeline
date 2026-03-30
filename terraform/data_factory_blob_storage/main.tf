
resource "azurerm_data_factory_dataset_delimited_text" "urbanlogicds" {
  name                = "urban_logic_ds"
  data_factory_id     = var.data_factory_id
  linked_service_name = var.linked_service_name

  column_delimiter    = ","
  row_delimiter       = "NEW"
  encoding            = "UTF-8"
  quote_character     = "x"
  escape_character    = "f"
  first_row_as_header = true
  null_value          = "NULL"

  azure_blob_storage_location {
    container = "silver"
    filename  = "urban_logic_requests_clean.csv"
  }
}

resource "azurerm_data_factory_dataset_parquet" "urbanlogicds" {
  name                = "urban_logic_parquet_ds"
  data_factory_id     = var.data_factory_id
  linked_service_name = var.linked_service_name
  
  # Parquet supports compression; common values are: snappy, gzip, lzo, brotli, none
  compression_codec   = "snappy"

  azure_blob_storage_location {
    container = "silver"
    filename  = "urban_logic_requests_clean.parquet"
  }
}