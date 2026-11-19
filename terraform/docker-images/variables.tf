variable "imagenes" {
  description = "Lista de imágenes Docker que deben existir"
  type        = list(string)
}

variable "forzar_borrado" {
  description = "Borrar imágenes aunque estén en uso por contenedores"
  type        = bool
  default     = false
}