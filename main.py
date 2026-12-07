from IA import obtener_consejo_ia
from ususarios import menu_acceso
from clima import consultar_clima
from historial import guardar_consulta, leer_historial
from estadisticas import (
    cantidad_consultas,
    ciudad_mas_consultada,
    temperatura_promedio,
    humedad_promedio,
    consultas_por_ciudad
)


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
                print("\n===== CONSEJO DE IA =====")

                consejo = obtener_consejo_ia(
                    temperatura=datos["temperatura"],
                    condicion_clima=datos["condicion"],
                    viento_kmh=datos["viento_kmh"],
                    humedad_porcentaje=datos["humedad"],
                    ciudad=datos["ciudad"]
                )

                print(consejo)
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
            print("\n===== ESTADÍSTICAS =====")
            print("Total de consultas:", cantidad_consultas())
            print("Ciudad más consultada:", ciudad_mas_consultada())
            print("Temperatura promedio:", temperatura_promedio(), "°C")
            print("Humedad promedio:", humedad_promedio(), "%")

            print("\nConsultas por ciudad:")
            conteo = consultas_por_ciudad()

            for ciudad, cantidad in conteo.items():
             print(ciudad, ":", cantidad)

        elif opcion == "4":
            print("¡Hasta luego!")
            break

        else:
            print("Opción incorrecta.")


usuario = menu_acceso()

if usuario:
    menu_principal(usuario)
