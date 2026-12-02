"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""

import pytest
from producto import Producto
from pedido import Pedido


def test_total_dos_productos():
    p1 = Producto("Monitor", 200.0)
    p2 = Producto("Cable HDMI", 15.0)
    pedido = Pedido("Carlos Gómez")

    pedido.agregar_producto(p1)
    pedido.agregar_producto(p2)

    assert pedido.calcular_total() == 215.0


def test_pedido_vacio():
    pedido = Pedido("Laura Pérez")

    assert pedido.calcular_total() == 0
    assert "Total: $0.00" in pedido.mostrar_resumen()


def test_rechazo_tipo_incorrecto():
    pedido = Pedido("Luis Torres")

    with pytest.raises(TypeError):
        pedido.agregar_producto("Esto no es un producto")

    with pytest.raises(TypeError):
        pedido.agregar_producto(12345)


def test_precio_invalido_producto():
    with pytest.raises(ValueError):
        Producto("Audífonos", 0)

    with pytest.raises(ValueError):
        Producto("Audífonos", -25.0)