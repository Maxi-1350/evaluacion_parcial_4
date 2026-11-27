# Sistema de gestion de peliculas

# Lista donde se guardaran las peliculas
peliculas = []


# Funcion para validar el titulo
def validar_titulo(titulo):
    return titulo.strip() != ""


# Funcion para validar la duracion
def validar_duracion(duracion):
    try:
        numero = int(duracion)
        return numero > 0
    except ValueError:
        return False


# Funcion para validar la calificacion
def validar_calificacion(calificacion):
    try:
        numero = float(calificacion)
        return 0.0 <= numero <= 10.0
    except ValueError:
        return False


# Funcion para mostrar el menu
def mostrar_menu():
    print("========== MENU PRINCIPAL ==========")
    print("1. Agregar pelicula")
    print("2. Buscar pelicula")
    print("3. Eliminar pelicula")
    print("4. Actualizar disponibilidad")
    print("5. Mostrar peliculas")
    print("6. Salir")


# Funcion para leer la opcion
def leer_opcion():
    while True:
        try:
            opcion = int(input("Seleccione una opcion (1-6): "))
            if 1 <= opcion <= 6:
                return opcion
            print("Ingrese un numero entre 1 y 6.")
        except ValueError:
            print("Debe ingresar un numero entero.")
creo estructura inicial y funciones
