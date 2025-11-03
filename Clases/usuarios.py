
    
class Usuario:
    def __init__(self, nombre, direccion, telefono):
        self.nombre = nombre.strip()
        self.nombre_key = self.nombre.lower()
        self.direccion = direccion.strip()
        self.telefono = telefono.strip()
        self.prestamos = []

    def actualizar_informacion(self, direccion=None, telefono=None):
        if direccion:
            self.direccion = direccion.strip()
        if telefono:
            self.telefono = telefono.strip()

    def registrar_prestamo(self, nombre_libro):
        self.prestamos.append(nombre_libro)

    def registrar_devolucion(self, nombre_libro):
        if nombre_libro in self.prestamos:
            self.prestamos.remove(nombre_libro)

    def mostrar_informacion(self):
        prestamos = ", ".join(self.prestamos) if self.prestamos else "Sin préstamos"
        return (f"Usuario: {self.nombre} | Dirección: {self.direccion} | "
                f"Teléfono: {self.telefono} | Préstamos: {prestamos}")