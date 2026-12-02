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

    def listar_disponibles(self):
        return [libro for libro in self.libros if libro._disponible == True]

    def prestar_por_titulo(self, titulo):
        libro = self.buscar_por_titulo(titulo)
        if libro is None:
            return False
        return libro.prestar() 
