// resource group 

resource "azurerm_resource_group" "urbanrg" {
  name     = var.resource_group_name
  location = var.location
}


// storage account

resource "azurerm_storage_account" "urbanlogicstorage2026" {
  name                     = "urbanlogicstorage2026"
  resource_group_name      = azurerm_resource_group.urbanrg.name
  location                 = azurerm_resource_group.urbanrg.location
  account_tier             = "Standard"
  account_replication_type = "GRS"

  tags = {
    environment = "staging"
  }
}


// storage container 

resource "azurerm_storage_container" "bronzecontainer"{
  name = "bronze"
  storage_account_id = azurerm_storage_account.urbanlogicstorage2026.id
  container_access_type = "private"
  depends_on = [azurerm_storage_account.urbanlogicstorage2026]
}

resource "azurerm_storage_container" "silvercontainer" {
  name                  = "silver"
  storage_account_id = azurerm_storage_account.urbanlogicstorage2026.id
  container_access_type = "private"
  depends_on = [azurerm_storage_account.urbanlogicstorage2026]
}


// postgresql server

resource "azurerm_postgresql_flexible_server" "urbanlogicserver" {
  name                          = var.postgres_server
  resource_group_name           = var.resource_group_name
  location                      = var.location
  version                       = "12"
  public_network_access_enabled = true
  administrator_login           = var.db_admin_login
  administrator_password        = var.db_admin_pass
  zone                          = "1"
  storage_tier = "P30"
  sku_name   = "B_Standard_B1ms"
  storage_mb = 32768

  depends_on = [
    azurerm_resource_group.urbanrg
  ]
  authentication {
    password_auth_enabled = true
  }

}


// postgresql database

resource "azurerm_postgresql_flexible_server_database" "urbanlogicdb" {
  name      = "urban_logic_db"
  server_id = azurerm_postgresql_flexible_server.urbanlogicserver.id
  collation = "en_US.utf8"
  charset   = "utf8"

  # prevent the possibility of accidental data loss
  lifecycle {
    prevent_destroy = false
  }
}

resource "azurerm_data_factory" "urbanlogic" {
  name                = "urbanlogic"
  location            = azurerm_resource_group.urbanrg.location
  resource_group_name = azurerm_resource_group.urbanrg.name
}

resource "azurerm_data_factory_linked_service_azure_blob_storage" "urbanlogicstoragels" {
  name              = "urbanlogic_blob_ls"
  data_factory_id   = azurerm_data_factory.urbanlogic.id
  connection_string = azurerm_storage_account.urbanlogicstorage2026.primary_connection_string
}

module "data_factory_blob_storage" {
  source = "./data_factory_blob_storage"
  data_factory_id = azurerm_data_factory.urbanlogic.id
  linked_service_name = azurerm_data_factory_linked_service_azure_blob_storage.urbanlogicstoragels.name
}