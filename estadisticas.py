import csv
from collections import Counter #contar cuántas veces aparece cada ciudad.
def leer_datos():#lee todas las filas del archivo y las devuelve en una lista de diccionarios.
    with open("historial_global.csv", "r", newline="", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)
        datos = list(lector)

    return datos
def cantidad_consultas():
    datos = leer_datos()#para obtener todos los registros.
    return len(datos)#cuenta cuántos registros hay
def ciudad_mas_consultada():
    datos = leer_datos()

    ciudades = []

    for fila in datos:
        ciudades.append(fila["Ciudad"])

    conteo = Counter(ciudades)#para contar las apariciones de cada ciudad

    if conteo:
        return conteo.most_common(1)[0][0]#para obtener la más consultada.

    return None
def temperatura_promedio():
    datos = leer_datos()

    if not datos:
        return 0

    temperaturas = []

    for fila in datos:
        temperaturas.append(float(fila["Temperatura_C"]))#agrega cada temperatura a la lista, convierte los valores del CSV en números decimales

    promedio = sum(temperaturas) / len(temperaturas)# sum() suma todas las temperaturas y len() cuenta cuántas temperaturas tenemos.

    return round(promedio, 2)#round(promedio, 2) redondea a dos decimales.
def humedad_promedio():#lo mismo que lo anterior pero con humedad.
    datos = leer_datos()

    if not datos:
        return 0

    humedades = []

    for fila in datos:
        humedades.append(float(fila["Humedad_Porcentaje"]))

    promedio = sum(humedades) / len(humedades)

    return round(promedio, 2)
def consultas_por_ciudad():
    datos = leer_datos()

    ciudades = []

    for fila in datos:
        ciudades.append(fila["Ciudad"])

    conteo = Counter(ciudades)

    return conteo
if __name__ == "__main__":
    print("Total de consultas:", cantidad_consultas())
    print("Ciudad más consultada:", ciudad_mas_consultada())
    print("Temperatura promedio:", temperatura_promedio(), "°C")
    print("Humedad promedio:", humedad_promedio(), "%")
    print("Consultas por ciudad:", consultas_por_ciudad())