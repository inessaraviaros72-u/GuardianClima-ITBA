import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")


def consultar_clima(ciudad):

    url = "https://api.openweathermap.org/data/2.5/weather"

    parametros = {
        "q": ciudad,
        "appid": API_KEY,
        "units": "metric",
        "lang": "es"
    }

    try:
        respuesta = requests.get(url, params=parametros, timeout=10)

        respuesta.raise_for_status()

        datos_api = respuesta.json()

        clima = {
            "ciudad": datos_api["name"],
            "temperatura": datos_api["main"]["temp"],
            "condicion": datos_api["weather"][0]["description"],
            "humedad": datos_api["main"]["humidity"],
            "viento_kmh": round(datos_api["wind"]["speed"] * 3.6, 2)
        }

        return clima

    except requests.exceptions.HTTPError:
        print("Error: ciudad no encontrada o API Key incorrecta.")
        return None

    except requests.exceptions.RequestException:
        print("Error de conexión con OpenWeather.")
        return None