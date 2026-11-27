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


# Funcion para agregar una pelicula
def agregar_pelicula(lista):
    titulo = input("Ingrese el titulo: ")

    if not validar_titulo(titulo):
        print("Error: titulo no valido.")
        return

    duracion = input("Ingrese la duracion en minutos: ")

    if not validar_duracion(duracion):
        print("Error: duracion no valida.")
        return

    calificacion = input("Ingrese la calificacion (0.0 a 10.0): ")

    if not validar_calificacion(calificacion):
        print("Error: calificacion no valida.")
        return

    pelicula = {
        "titulo": titulo.strip(),
        "duracion": int(duracion),
        "calificacion": float(calificacion),
        "disponible": False
    }

    lista.append(pelicula)
    print("Pelicula agregada correctamente.")


# Funcion para buscar una pelicula
def buscar_pelicula(lista, titulo):
    for posicion in range(len(lista)):
        if lista[posicion]["titulo"] == titulo:
            return posicion
    return -1


# Funcion para eliminar una pelicula
def eliminar_pelicula(lista):
    titulo = input("Ingrese el titulo que desea eliminar: ")
    posicion = buscar_pelicula(lista, titulo)

    if posicion != -1:
        lista.pop(posicion)
        print("Pelicula eliminada correctamente.")
    else:
        print("La pelicula no se encuentra registrada.")
        Agrego funciones para registrar buscar y eliminar peliculas
