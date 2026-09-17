terraform {
  required_providers {
    local = {
      source  = "hashicorp/local"
      version = "~> 2.0"
    }
  }
}

resource "local_file" "hola" {
  filename = "${path.module}/mensaje.txt"
  content  = "¡Hola! Este archivo fue creado por Terraform en mi PC local.\n"
}
