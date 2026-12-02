"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""

from producto import Producto
from pedido import Pedido


if __name__ == "__main__":
    p1 = Producto("Teclado mecánico", 75.50)
    p2 = Producto("Mouse inalámbrico", 34.50)

    pedido = Pedido("Ana Martínez")
    pedido.agregar_producto(p1)
    pedido.agregar_producto(p2)

    print(f"Total del pedido: ${pedido.calcular_total():.2f}\n")
    print(pedido.mostrar_resumen())