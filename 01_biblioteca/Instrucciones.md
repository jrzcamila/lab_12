# Ejercicio 1 — Continuación del prelaboratorio
**Copia tu `biblioteca.py` original** aquí. Mantén `Libro` (titulo, autor, anio, _disponible, prestar, devolver, mostrar_info) y `Biblioteca` (libros, agregar_libro, buscar_por_titulo).
Agrega `listar_disponibles()` y `prestar_por_titulo(titulo)`. El segundo debe devolver False si el libro no existe o no está disponible. Escribe tres tests que cubran: libro encontrado, préstamo válido, repetido o inexistente.

class Libro:
    def __init__(self, titulo, autor, anio):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self._disponible = True

    def prestar(self):
        if self._disponible:
            self._disponible = False
            return True
        return False

    def devolver(self):
        self._disponible = True

    def mostrar_info(self):
        estado = "Disponible" if self._disponible else "Prestado"
        return f"Título: {self.titulo} | Autor: {self.autor} | Estado: {estado}"


class Biblioteca:
    def __init__(self):
        self.libros = []

    def agregar_libro(self, libro):
        self.libros.append(libro)

    def buscar_por_titulo(self, titulo):
        for libro in self.libros:
            if libro.titulo.lower() == titulo.lower():
                return libro
        return None


# 3. Pruebas obligatorias

if __name__ == "__main__":
    # a. Crea una Biblioteca y tres objetos Libro diferentes
    mi_biblioteca = Biblioteca()
    libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", 1967)
    libro2 = Libro("1984", "George Orwell", 1949)
    libro3 = Libro("El principito", "Antoine de Saint-Exupéry", 1943)

    # b. Agrega los tres libros al catálogo
    mi_biblioteca.agregar_libro(libro1)
    mi_biblioteca.agregar_libro(libro2)
    mi_biblioteca.agregar_libro(libro3)

    # c. Busca un libro por su título, verifica que fue encontrado y muestra su información
    print("--- Prueba c: Buscar libro existente ---")
    encontrado = mi_biblioteca.buscar_por_titulo("1984")
    if encontrado is not None:
        print("Libro encontrado:", encontrado.mostrar_info())
    else:
        print("El libro no fue encontrado.")

    # d. Préstalo, muestra nuevamente la información y comprueba que cambió a «Prestado»
    print("\n--- Prueba d: Prestar libro ---")
    if encontrado is not None:
        encontrado.prestar()
        print("Después de prestar:", encontrado.mostrar_info())

    # e. Intenta prestarlo otra vez: no debe producirse un segundo préstamo
    print("\n--- Prueba e: Intentar prestar de nuevo ---")
    if encontrado is not None:
        segundo_prestamo = encontrado.prestar()
        if not segundo_prestamo:
            print("Operación rechazada: el libro ya se encontraba prestado.")
        print("Estado actual:", encontrado.mostrar_info())

    # f. Devuélvelo y comprueba que su estado es «Disponible»
    print("\n--- Prueba f: Devolver libro ---")
    if encontrado is not None:
        encontrado.devolver()
        print("Después de devolver:", encontrado.mostrar_info())

    # g. Busca un título inexistente y comprueba que se obtiene None
    print("\n--- Prueba g: Buscar título inexistente ---")
    no_encontrado = mi_biblioteca.buscar_por_titulo("Don Quijote de la Mancha")
    print("Resultado de búsqueda inexistente:", no_encontrado)