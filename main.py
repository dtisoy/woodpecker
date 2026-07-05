import menu
import administrador_ciclos


def crear_nuevo_entrenamiento():

    administrador_ciclos.configuracion_inicial()
    administrador_ciclos.comenzar_ciclo(semanas=4)

    mensaje = "[+] ¡Entrenamiento creado exitosamente!"
    margen = "-" * (len(mensaje))
    print()
    print(margen)
    print(mensaje)
    print(margen)
    print()


def main():
    existe_entrenamiento = administrador_ciclos.validar_existencia_entrenamiento()
    opcion = menu.mostrar_menu_principal(existe_entrenamiento)

    match opcion:
        case "1":
            advertencia = menu.mostrar_advertencia()
            if advertencia:
                crear_nuevo_entrenamiento()
                administrador_ciclos.abrir_sesion_entrenamiento()
            else:
                print("Saliendo...")
        case "2":
            administrador_ciclos.abrir_sesion_entrenamiento()
        case "q":
            print("saliendo...")
    # cualquier otro caso 
    # se controla en el while del cuando se muestra el menú

main()
