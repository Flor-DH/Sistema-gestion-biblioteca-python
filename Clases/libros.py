
class Libro:
    def __init__(self, nombre, autor, año_de_publicacion, categoria, disponibilidad=True):
        self.nombre = nombre.strip()
        self.nombre_key = self.nombre.lower()
        self.autor = autor.strip()
        self.año_de_publicacion = año_de_publicacion
        self.categoria = categoria.strip()
        self.disponibilidad = bool(disponibilidad)

    def actualizar_disponibilidad(self, disponibilidad: bool):
        self.disponibilidad = bool(disponibilidad)

    def mostrar_informacion(self):
        estado = "Disponible" if self.disponibilidad else "Prestado"
        return (f"Libro: {self.nombre} | Autor: {self.autor} | "
                f"Año: {self.año_de_publicacion} | Categoría: {self.categoria} | Estado: {estado}")