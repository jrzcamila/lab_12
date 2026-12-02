"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""

class Producto:
    def __init__(self, nombre, precio):
        if precio <= 0:
            raise ValueError("El precio del producto debe ser mayor que 0.")
        self.nombre = nombre
        self.precio = precio

    def mostrar_info(self):
        return f"Producto: {self.nombre} | Precio: ${self.precio:.2f}"