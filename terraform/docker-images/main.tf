terraform {
  required_providers {
    docker = { source = "kreuzwerker/docker", version = "~> 3.0" }
  }
}

provider "docker" {}

resource "docker_image" "imagenes" {
  for_each = toset(var.imagenes)

  name         = each.value
  keep_locally = false              # al quitarla de la lista, se borra del PC
  force_remove = var.forzar_borrado # borra aunque haya contenedores usándola
}

output "imagenes_gestionadas" {
  value = { for k, img in docker_image.imagenes : k => img.image_id }
}
