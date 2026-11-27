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


def agregar_tarea(lista_tareas):
    print("\n--- Agregar nueva tarea ---")
    descripcion = input("Ingrese la descripción de la tarea: ")
    if not validar_descripcion(descripcion):
        print("Error: La descripción no puede estar vacía ni contener solo espacios en blanco.")
        return

    texto_prioridad = input("Ingrese la prioridad (entero entre 1 y 10): ").strip()
    try:
        prioridad = int(texto_prioridad)
    except ValueError:
        print("Error: La prioridad debe ser un número entero entre 1 y 10.")
        return

    if not validar_prioridad(prioridad):
        print("Error: La prioridad debe ser un número entero entre 1 y 10 (incluidos).")
        return

    texto_tiempo = input("Ingrese el tiempo estimado en horas (decimal mayor que 0): ").strip().replace(",", ".")
    try:
        tiempo_estimado = float(texto_tiempo)
    except ValueError:
        print("Error: El tiempo estimado debe ser un número decimal mayor que cero.")
        return

    if not validar_tiempo_estimado(tiempo_estimado):
        print("Error: El tiempo estimado debe ser un número decimal mayor que cero.")
        return

    tarea = {
        "descripcion": descripcion,
        "prioridad": prioridad,
        "tiempo_estimado": tiempo_estimado,
        "completada": False
    }
    lista_tareas.append(tarea)
    print("Tarea agregada con éxito.")


def buscar_tarea(lista_tareas, descripcion_buscada):
    for indice in range(len(lista_tareas)):
        if lista_tareas[indice]["descripcion"] == descripcion_buscada:
            return indice
    return -1


def eliminar_tarea(lista_tareas):
    print("\n--- Eliminar tarea ---")
    descripcion = input("Ingrese la descripción de la tarea a eliminar: ")
    posicion = buscar_tarea(lista_tareas, descripcion)

    if posicion != -1:
        lista_tareas.pop(posicion)
        print(f"Tarea en posición {posicion} eliminada correctamente.")
    else:
        print(f"La tarea '{descripcion}' no se encuentra registrada.")
