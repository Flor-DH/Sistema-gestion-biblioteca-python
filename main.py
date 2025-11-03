
from Clases.libros import Libro
from Clases.usuarios import Usuario

libros = []                
usuarios = []              
libros_disponibles = []    
libros_prestados = []      

def buscar_libro_por_nombre(nombre):
    key = nombre.strip().lower()
    return next((l for l in libros if l.nombre_key == key), None)

def buscar_usuario_por_nombre(nombre):
    key = nombre.strip().lower()
    return next((u for u in usuarios if u.nombre_key == key), None)

def registrar_libro():
    nombre = input("Ingrese el nombre del libro: ").strip()
    autor = input("Nombre del autor del libro: ").strip()
    try:
        año_de_publicacion = int(input("Año de publicación del libro: ").strip())
    except ValueError:
        print("Año inválido, se guardará como 0.")
        año_de_publicacion = 0
    categoria = input("Categoría del libro: ").strip()
    disponibilidad = True

    if buscar_libro_por_nombre(nombre):
        print("Ya existe un libro con ese nombre. No se registró.")
        return

    libro = Libro(nombre, autor, año_de_publicacion, categoria, disponibilidad)
    libros.append(libro)
    if libro.disponibilidad:
        libros_disponibles.append(libro.nombre)
    print("Libro registrado con éxito.")

def registrar_usuario():
    nombre = input("Nombre del usuario: ").strip()
    if buscar_usuario_por_nombre(nombre):
        print("Ya existe un usuario con ese nombre.")
        return
    direccion = input("Dirección del usuario: ").strip()
    telefono = input("Teléfono del usuario: ").strip()
    usuario = Usuario(nombre, direccion, telefono)
    usuarios.append(usuario)
    print("Usuario registrado con éxito.")

def registrar_prestamo():
    nombre_usuario = input("Nombre del usuario que pide el préstamo: ").strip()
    usuario = buscar_usuario_por_nombre(nombre_usuario)
    if not usuario:
        print("Usuario no encontrado. Registre al usuario primero.")
        return

    nombre_libro = input("Nombre del libro a prestar: ").strip()
    libro = buscar_libro_por_nombre(nombre_libro)
    if not libro:
        print("Libro no encontrado en el catálogo.")
        return

    if not libro.disponibilidad:
        print("El libro no está disponible (ya está prestado).")
        return

    libro.actualizar_disponibilidad(False)
    usuario.registrar_prestamo(libro.nombre)

    if libro.nombre in libros_disponibles:
        libros_disponibles.remove(libro.nombre)
        libros_prestados.append({"libro": libro.nombre, "usuario": usuario.nombre})    
        print(f"Préstamo registrado: {libro.nombre} -> {usuario.nombre}")


def registrar_devolucion():
    nombre_usuario = input("Nombre del usuario que devuelve el libro: ").strip()
    usuario = buscar_usuario_por_nombre(nombre_usuario)
    if not usuario:
        print("Usuario no encontrado.")
        return

    nombre_libro = input("Nombre del libro que devuelve: ").strip()
    libro = buscar_libro_por_nombre(nombre_libro)

    if not libro:
        usuario.registrar_devolucion(nombre_libro)

        for prestamo in libros_prestados:
            if prestamo["libro"].lower() == nombre_libro.lower() and prestamo["usuario"].lower() == usuario.nombre_key:
                libros_prestados.remove(prestamo)
                break

        print("Devolución procesada (libro no estaba en catálogo local).")
        return

    libro.actualizar_disponibilidad(True)
    usuario.registrar_devolucion(libro.nombre)

    for prestamo in libros_prestados:
        if prestamo["libro"].lower() == libro.nombre.lower() and prestamo["usuario"].lower() == usuario.nombre_key:
            libros_prestados.remove(prestamo)
            break

    print(f"Devolución registrada: {libro.nombre} de {usuario.nombre_key}")


def mostrar_libros():
    if not libros:
        print("No hay libros registrados.")
        return
    print("\n--- Catálogo completo ---")
    for l in libros:
        print(l.mostrar_informacion())
    print("\n--- Libros disponibles (lista rápida) ---")
    if libros_disponibles:
        for nombre in libros_disponibles:
            print(f"- {nombre}")
    else:
        print("No hay libros disponibles en este momento.")

def mostrar_usuarios():
    if not usuarios:
        print("No hay usuarios registrados.")
        return
    print("\n--- Usuarios ---")
    for u in usuarios:
        print(u.mostrar_informacion())

# ----- menú -----
def mostrar_menu():
    print("\n --- Menú de Gestión Biblioteca ---")
    print("1. Registrar Libro")
    print("2. Registrar Usuario")
    print("3. Registrar Préstamo")
    print("4. Registrar Devolución")
    print("5. Mostrar información y disponibilidad de los libros")
    print("6. Mostrar información acerca de usuarios")
    print("7. Salir")

def main():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "1":
            registrar_libro()
        elif opcion == "2":
            registrar_usuario()
        elif opcion == "3":
            registrar_prestamo()
        elif opcion == "4":
            registrar_devolucion()
        elif opcion == "5":
            mostrar_libros()
        elif opcion == "6":
            mostrar_usuarios()
        elif opcion == "7":
            print("Saliendo. ¡Hasta luego!")
            break
        else:
            print("Opción inválida. Intente nuevamente.")

if __name__ == "__main__":
    main()