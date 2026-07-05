def mostrar_menu_principal(existe_entre=False):
    opciones_disponibles = ["1", "2", "q"]
    title = "¡Bienvenido a woodpecker!"
    margen = "=" * (len(title) + 16)
    print()
    print(margen)
    print("\t" + title.upper())
    print(margen)
    print()

    print("1. Generar nuevo ciclo de entrenamiento")
    if existe_entre:
        print("2. Iniciar sesión de puzzles (ciclo actual)")
    print()
    print("Presionar 'q' para salir")
    print()
    while True:
        opcion = input("Seleccione una opción: ")
        if opcion in opciones_disponibles:
            return opcion
        else:
            mensaje = "[x] seleccione una opcion correcta..."
            print(mensaje)
            print()


def mostrar_advertencia():
    print()
    print("¡¡¡¡advertencia!!!!!".upper())
    print()
    print("¡Esta acción eliminara cualquier progreso actual!")
    continuar = input("¿Desea continuar? (N/s): ")
    print()
    return True if continuar.lower() == "s" else False
