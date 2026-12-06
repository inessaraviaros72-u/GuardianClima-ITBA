import streamlit as st
import requests

st.title("🌤️ Mi aplicación del clima")

st.write("Consulta el clima actual de cualquier ciudad.")

# Recuperar la clave privada
API_KEY = st.secrets["OPENWEATHER_API_KEY"]

ciudad = st.text_input("Ingresa una ciudad:")

if st.button("Consultar clima"):

    if ciudad.strip() == "":
        st.warning("Ingresa una ciudad.")

    else:
        try:
            # Buscar las coordenadas de la ciudad
            url_geo = "https://api.openweathermap.org/geo/1.0/direct"

            parametros_geo = {
                "q": ciudad.strip() + ",AR",
                "limit": 1,
                "appid": API_KEY
            }

            respuesta = requests.get(
                url_geo,
                params=parametros_geo,
                timeout=10
            )

            respuesta.raise_for_status()
            ubicaciones = respuesta.json()

            if not ubicaciones:
                st.error("No se encontro la ciudad.")

            else:
                lat = ubicaciones[0]["lat"]
                lon = ubicaciones[0]["lon"]

                # Consultar el clima
                url_clima = "https://api.openweathermap.org/data/2.5/weather"

                parametros_clima = {
                    "lat": lat,
                    "lon": lon,
                    "appid": API_KEY,
                    "units": "metric",
                    "lang": "es"
                }

                respuesta_clima = requests.get(
                    url_clima,
                    params=parametros_clima,
                    timeout=10
                )

                respuesta_clima.raise_for_status()
                datos = respuesta_clima.json()

                # Mostrar resultados
                st.subheader(datos["name"])

                st.metric(
                    "Temperatura",
                    str(round(datos["main"]["temp"], 1)) + " °C"
                )

                st.write(
                    "Estado del clima:",
                    datos["weather"][0]["description"]
                )

                st.write(
                    "Sensacion termica:",
                    datos["main"]["feels_like"], "°C"
                )

                st.write(
                    "Humedad:",
                    datos["main"]["humidity"], "%"
                )

                st.write(
                    "Viento:",
                    datos["wind"]["speed"], "m/s"
                )

                st.write(
                    "Presion atmosferica:",
                    datos["main"]["pressure"], "hPa"
                )

        except requests.HTTPError as error:
            if respuesta_clima.status_code == 401:
                st.error("La clave API no es valida o todavia no esta activada.")
            else:
                st.error("Error al consultar el servicio meteorologico.")

        except requests.RequestException:
            st.error("No se pudo conectar con OpenWeather.")

        except (KeyError, IndexError, TypeError):
            st.error("No se pudieron procesar los datos.")