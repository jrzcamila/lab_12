"""Escribe aquí al menos 3 pruebas pytest de tu propia biblioteca.

Sugerencias: buscar título existente, rechazo de segundo préstamo,
lista de libros disponibles tras prestar uno.
"""
from biblioteca import Biblioteca, Libro


def test_buscar_titulo_existente():
    biblio = Biblioteca()
    libro = Libro("Cien años de soledad", "Gabriel García Márquez", 1967)
    biblio.agregar_libro(libro)

    resultado = biblio.buscar_por_titulo("cien años de soledad")

    assert resultado is not None
    assert resultado.titulo == "Cien años de soledad"
    assert resultado.autor == "Gabriel García Márquez"


def test_rechazo_segundo_prestamo():
    biblio = Biblioteca()
    libro = Libro("1984", "George Orwell", 1949)
    biblio.agregar_libro(libro)

    primer_intento = biblio.prestar_por_titulo("1984")
    segundo_intento = biblio.prestar_por_titulo("1984")

    assert primer_intento is True
    assert segundo_intento is False
    assert "Prestado" in libro.mostrar_info()


def test_lista_disponibles_tras_prestar():
    biblio = Biblioteca()
    libro1 = Libro("1984", "George Orwell", 1949)
    libro2 = Libro("El principito", "Antoine de Saint-Exupéry", 1943)
    libro3 = Libro("Fahrenheit 451", "Ray Bradbury", 1953)

    biblio.agregar_libro(libro1)
    biblio.agregar_libro(libro2)
    biblio.agregar_libro(libro3)

    biblio.prestar_por_titulo("1984")
    disponibles = biblio.listar_disponibles()

    assert len(disponibles) == 2
    assert libro1 not in disponibles
    assert libro2 in disponibles
    assert libro3 in disponibles


def test_buscar_y_prestar_titulo_inexistente():
    biblio = Biblioteca()
    libro = Libro("El principito", "Antoine de Saint-Exupéry", 1943)
    biblio.agregar_libro(libro)

    assert biblio.buscar_por_titulo("Don Quijote") is None
    assert biblio.prestar_por_titulo("Don Quijote") is False