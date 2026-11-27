def mostrar_menu():
    print()
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Agregar tarea")
    print("2. Buscar tarea")
    print("3. Eliminar tarea")
    print("4. Actualizar estado")
    print("5. Mostrar tareas")
    print("6. Salir")
    print("=====================================")


def leer_opcion():
    while True:
        entrada = input("Seleccione una opción (1-6): ").strip()
        try:
            opcion = int(entrada)
            if 1 <= opcion <= 6:
                return opcion
        except ValueError:
            pass
        print("Opción inválida. Ingrese un número entero entre 1 y 6.")


def validar_descripcion(descripcion):
    if type(descripcion) is not str:
        return False
    return len(descripcion.strip()) > 0


def validar_prioridad(prioridad):
    if type(prioridad) is not int:
        return False
    return 1 <= prioridad <= 10


def validar_tiempo_estimado(tiempo_estimado):
    if type(tiempo_estimado) is not float:
        return False
    return tiempo_estimado > 0
