
from ususarios import menu_acceso
from clima import consultar_clima
from historial import guardar_consulta, leer_historial


def menu_principal(usuario):

    while True:
        print("\n===== GUARDIAN CLIMA =====")
        print("1. Consultar clima")
        print("2. Ver mi historial")
        print("3. Ver estadísticas")
        print("4. Salir")

        opcion = input("Elegí una opción: ")

        if opcion == "1":
            ciudad = input("Ingresá una ciudad: ")

            datos = consultar_clima(ciudad)

            if datos:
                print("\nINFORMACIÓN DEL CLIMA")
                print("Ciudad:", datos["ciudad"])
                print("Temperatura:", datos["temperatura"], "°C")
                print("Condición:", datos["condicion"])
                print("Humedad:", datos["humedad"], "%")
                print("Viento:", datos["viento_kmh"], "km/h")

                guardar_consulta(usuario, datos)
                print("Consulta guardada correctamente.")

        elif opcion == "2":
            ciudad = input("Ingresá una ciudad: ")

            registros = leer_historial(usuario, ciudad)

            if registros:
                print("\n===== MI HISTORIAL =====")

                for fila in registros:
                    print("Fecha:", fila["Fecha/Hora"])
                    print("Ciudad:", fila["Ciudad"])
                    print("Temperatura:", fila["Temperatura_C"], "°C")
                    print("Condición:", fila["Condicion_Clima"])
                    print("-----------------------")
            else:
                print("No hay consultas registradas para esa ciudad.")

        elif opcion == "3":
            print("Estadísticas: próximamente.")

        elif opcion == "4":
            print("¡Hasta luego!")
            break

        else:
            print("Opción incorrecta.")


usuario = menu_acceso()

if usuario:
    menu_principal(usuario)
