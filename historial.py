import csv
from datetime import datetime
def guardar_consulta(usuario, clima):

    with open("historial_global.csv", "a", newline="", encoding="utf-8") as archivo:

        columnas = [
            "NombreDeUsuario",
            "Ciudad",
            "FechaHora",
            "Temperatura_C",
            "Condicion_Clima",
            "Humedad_Porcentaje",
            "Viento_kmh"
        ]

        escritor = csv.DictWriter(archivo, fieldnames=columnas)

        if archivo.tell() == 0:
            escritor.writeheader()

        registro = {
            "NombreDeUsuario": usuario,
            "Ciudad": clima["ciudad"],
            "FechaHora": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
            "Temperatura_C": clima["temperatura"],
            "Condicion_Clima": clima["condicion"],
            "Humedad_Porcentaje": clima["humedad"],
            "Viento_kmh": clima["viento_kmh"]
        }

        escritor.writerow(registro)
def leer_historial(usuario, ciudad):

    with open("historial_global.csv", "r", newline="", encoding="utf-8") as archivo:

        lector = csv.DictReader(archivo)

        registros = []

        for fila in lector:
            if fila["NombreDeUsuario"] == usuario and fila["Ciudad"].lower() == ciudad.lower():
                registros.append(fila)

    return registros