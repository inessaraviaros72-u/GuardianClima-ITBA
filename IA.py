from dotenv import load_dotenv
load_dotenv()
import os
from google import genai


def obtener_consejo_ia(
    temperatura: float,
    condicion_clima: str,
    viento_kmh: float,
    humedad_porcentaje: float,
    ciudad: str | None = None,
    api_key: str | None = None,
) -> str:
    """
    Genera un consejo breve y práctico de vestimenta a partir de datos climáticos.
    No lanza excepciones hacia afuera para que el menú principal siga funcionando.
    """
    clave = api_key or os.environ.get("GEMINI_API_KEY")
    if not clave:
        return (
            "No se pudo generar el consejo con IA en este momento "
            "(falta configurar GEMINI_API_KEY en el entorno)."
        )

    ubicacion_texto = f" en {ciudad}" if ciudad else ""
    prompt = (
        "Sos un asistente práctico de vestimenta. Dá un consejo breve, claro y útil "
        "sobre cómo vestirse hoy según estos datos meteorológicos. "
        "Respondé en español y en un máximo de 3 o 4 líneas.\n"
        f"Contexto{ubicacion_texto}: "
        f"temperatura {temperatura} °C, condición '{condicion_clima}', "
        f"humedad {humedad_porcentaje}%, viento {viento_kmh} km/h."
    )

    try:
        cliente = genai.Client(api_key=clave)
        respuesta = cliente.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )
        texto = (respuesta.text or "").strip()
        if not texto:
            return "No se pudo generar el consejo con IA en este momento."
        return texto
    except Exception as exc:
        print(f"[Error IA]: {exc}")
        return "No se pudo generar el consejo con IA en este momento."


if __name__ == "__main__":
    # Prueba rápida local (asegurate de tener GEMINI_API_KEY cargada en tu entorno)
    consejo = obtener_consejo_ia(
        temperatura=22.5,
        condicion_clima="cielo claro",
        viento_kmh=14.0,
        humedad_porcentaje=55,
        ciudad="Buenos Aires",
    )
    print(consejo)
