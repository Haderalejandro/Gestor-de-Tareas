# =============================================================
# mi_gestor_tareas.py
# Proyecto integrador: Gestor de Tareas (To-Do List)
# Autor: Hader Alejandro Báez Méndez
# Materia: Lógica de Programación
# =============================================================


def obtener_tareas():
    """
    Inicializa y retorna una lista de tareas de ejemplo.

    No recibe parámetros.

    Retorna:
        list: Lista de diccionarios con las claves
              'descripcion' (str) y 'completada' (bool).
    """
    return [
        {"descripcion": "Estudiar el capitulo 11 de Trejos Buritica", "completada": False},
        {"descripcion": "Completar el ejercicio de funciones recursivas", "completada": True},
        {"descripcion": "Revisar los apuntes de clase de logica",       "completada": False},
    ]


def mostrar_tareas(lista_tareas):
    """
    Muestra en pantalla las tareas numeradas con su estado.

    Parametros:
        lista_tareas (list): Lista de diccionarios de tareas.

    No retorna ningun valor.
    """
    if not lista_tareas:
        print("  No hay tareas registradas.")
        return

    print("\n--- Lista de Tareas ---")
    for i, tarea in enumerate(lista_tareas):
        estado = "[X]" if tarea["completada"] else "[ ]"
        print(f"  {i + 1}. {estado} {tarea['descripcion']}")
    print("-" * 26)


def agregar_tarea(lista_tareas, descripcion):
    """
    Agrega una nueva tarea pendiente a la lista.

    Parametros:
        lista_tareas (list): Lista actual de tareas.
        descripcion  (str):  Texto descriptivo de la nueva tarea.

    Retorna:
        list: La lista de tareas con el nuevo elemento incluido.
    """
    nueva_tarea = {
        "descripcion": descripcion.strip(),
        "completada" : False
    }
    lista_tareas.append(nueva_tarea)
    print(f"\n  Tarea agregada: '{descripcion.strip()}'")
    return lista_tareas


def marcar_completada(lista_tareas, posicion):
    """
    Marca como completada la tarea en la posicion indicada.

    Parametros:
        lista_tareas (list): Lista de tareas.
        posicion     (int):  Numero de la tarea (basado en 1).

    No retorna ningun valor; modifica directamente la lista original.
    Maneja el error si la posicion ingresada no existe.
    """
    try:
        indice = posicion - 1
        if indice < 0:
            raise IndexError
        lista_tareas[indice]["completada"] = True
        print(f"\n  Tarea {posicion} marcada como completada.")
    except IndexError:
        print(f"\n  Error: la posicion {posicion} no existe en la lista.")


def contar_tareas_pendientes(lista_tareas, indice=0):
    """
    Cuenta de forma recursiva cuantas tareas estan pendientes.

    Parametros:
        lista_tareas (list): Lista de tareas.
        indice       (int):  Indice actual de la recursion (por defecto 0).

    Retorna:
        int: Numero total de tareas cuyo campo 'completada' es False.

    Logica recursiva:
        Caso base:     si indice == len(lista_tareas), retorna 0.
        Caso recursivo: si la tarea actual es pendiente suma 1 y avanza;
                        si esta completada, avanza sin sumar.
    """
    # Caso base: se llego al final de la lista
    if indice == len(lista_tareas):
        return 0

    # Determina si la tarea actual es pendiente (1) o completada (0)
    es_pendiente = 1 if not lista_tareas[indice]["completada"] else 0

    # Caso recursivo: suma actual + resultado de las tareas restantes
    return es_pendiente + contar_tareas_pendientes(lista_tareas, indice + 1)


def mostrar_menu():
    """
    Imprime en pantalla el menu principal del gestor.

    No recibe parametros ni retorna ningun valor.
    """
    print("\n" + "=" * 42)
    print("       Gestor de Tareas (To-Do List)")
    print("=" * 42)
    print("  1. Ver tareas")
    print("  2. Agregar tarea")
    print("  3. Marcar tarea como completada")
    print("  4. Mostrar total de tareas pendientes")
    print("  5. Salir")
    print("=" * 42)


def main():
    """
    Funcion principal: inicializa el gestor y ejecuta el menu interactivo.

    No recibe parametros ni retorna ningun valor.
    """
    lista_tareas = obtener_tareas()
    banderaSalir = False

    print("\nBienvenido al Gestor de Tareas (To-Do List)")

    while not banderaSalir:
        mostrar_menu()
        opcion = input("  Seleccione una opcion: ")

        if opcion == "1":
            mostrar_tareas(lista_tareas)
        elif opcion == "2":
            descripcion = input("  Descripcion de la nueva tarea: ")
            lista_tareas = agregar_tarea(lista_tareas, descripcion)
        elif opcion == "3":
            mostrar_tareas(lista_tareas)
            try:
                posicion = int(input("  Numero de la tarea a marcar: "))
                marcar_completada(lista_tareas, posicion)
            except ValueError:
                print("  Error: ingrese un numero entero valido.")
        elif opcion == "4":
            pendientes = contar_tareas_pendientes(lista_tareas)
            print(f"\n  Total de tareas pendientes: {pendientes}")
        elif opcion == "5":
            banderaSalir = True
            print("\n  Gracias por usar el Gestor de Tareas. Hasta pronto!")
        else:
            print("  Opcion no valida. Seleccione entre 1 y 5.")


if __name__ == "__main__":
    main()
