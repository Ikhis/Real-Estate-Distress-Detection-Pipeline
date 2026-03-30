variable "location" {
  type = string
  default = "Canada Central"
}

variable "resource_group_name" {
  type = string
  default = "urbanrg"
}

variable "db_admin_login" {
  type = string
  sensitive = true
}

variable "db_admin_pass" {
  type = string
  sensitive = true
}

variable "postgres_server" {
  type = string
  default = "urbanlogicserver"
}