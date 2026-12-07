# GuardianClima ITBA 🌦️

Aplicación desarrollada en Python que permite consultar información meteorológica mediante la API de OpenWeatherMap, guardar un historial de consultas y obtener estadísticas sobre los datos registrados.

## 1. Requisitos previos

Para ejecutar el proyecto se necesita:

- Python 3.10 o superior.
- Conexión a Internet.
- Una cuenta en OpenWeatherMap para obtener una API Key.
- Git (opcional, para clonar el repositorio).

## 2. Configuración del entorno

### Clonar el repositorio

Descargar el proyecto desde GitHub:

```bash
git clone https://github.com/inessaraviaros72-u/GuardianClima-ITBA.git
```

Ingresar a la carpeta:

```bash
cd GuardianClima-ITBA
```

### Instalar las librerías necesarias

El proyecto utiliza las siguientes librerías externas:

- `requests`: permite realizar solicitudes HTTP a la API de OpenWeatherMap.
- `python-dotenv`: permite cargar las claves de acceso almacenadas en un archivo `.env`.

Para instalarlas, ejecutar en la terminal:

```bash
python -m pip install requests python-dotenv
```

Las demás herramientas utilizadas, como `csv`, `datetime`, `os` y `collections`, pertenecen a la biblioteca estándar de Python y no requieren instalación adicional.

## 3. Configuración de las API Keys

### API utilizada

El proyecto utiliza una API Key de **OpenWeatherMap**, necesaria para obtener información meteorológica de las ciudades consultadas.

Esta API proporciona datos como:

- Temperatura.
- Condición climática.
- Humedad.
- Velocidad del viento.

### ¿Dónde conseguir la API Key?

1. Ingresar a https://openweathermap.org/.
2. Crear una cuenta o iniciar sesión.
3. Acceder a la sección de API Keys: https://home.openweathermap.org/api_keys.
4. Generar una nueva clave de acceso.

### ¿Cómo configurar la clave?

Para proteger la información de acceso, la API Key no debe escribirse directamente en el código fuente ni compartirse públicamente.

En la carpeta principal del proyecto, crear un archivo llamado `.env`.

Dentro del archivo escribir:

```text
API_KEY=TU_CLAVE_DE_OPENWEATHER
```

Reemplazar `TU_CLAVE_DE_OPENWEATHER` por la clave obtenida en OpenWeatherMap.

El archivo `clima.py` utiliza la librería `python-dotenv` para recuperar automáticamente esta variable de entorno.

El código correspondiente es:

```python
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
```

**Importante:** el archivo `.env` contiene información privada y no debe subirse al repositorio de GitHub.

Para evitarlo, incluir en el archivo `.gitignore`:

```text
.env
__pycache__/
```

Cada integrante que ejecute el proyecto deberá configurar su propia API Key en su archivo `.env`.

## 4. Ejecución de la aplicación

Una vez configurado el entorno y la API Key, ejecutar desde la carpeta principal:

```bash
python main.py
```

### Flujo de menús

La aplicación presenta primero un menú de acceso:

**Menú de acceso**

1. Iniciar sesión.
2. Registrar nuevo usuario.
3. Salir de la aplicación.

Los usuarios se almacenan en el archivo `usuarios_simulados.csv`.

Al iniciar sesión correctamente o completar un registro, se accede al menú principal.

**Menú principal**

1. Consultar clima.
2. Ver mi historial.
3. Ver estadísticas.
4. Salir.

### Funcionalidades

**1. Consultar clima**

Permite ingresar el nombre de una ciudad y obtener información meteorológica actual mediante OpenWeatherMap.

Cada consulta realizada correctamente se guarda automáticamente en `historial_global.csv`, asociada al usuario que inició sesión.

**2. Ver mi historial**

Permite consultar los registros históricos del usuario, incluyendo información como:

- Ciudad consultada.
- Fecha y hora.
- Temperatura.
- Condición climática.

**3. Ver estadísticas**

Procesa los registros almacenados en el historial global y calcula:

- Cantidad total de consultas.
- Ciudad más consultada.
- Temperatura promedio.
- Humedad promedio.
- Cantidad de consultas por ciudad.

**4. Salir**

Finaliza la ejecución de la aplicación.

## 5. Archivos principales del proyecto

| Archivo | Función |
|---|---|
| `main.py` | Ejecuta la aplicación y administra el menú principal. |
| `clima.py` | Realiza las consultas meteorológicas a OpenWeatherMap. |
| `ususarios.py` | Gestiona el registro e inicio de sesión de usuarios. |
| `historial.py` | Guarda y recupera las consultas realizadas. |
| `estadisticas.py` | Calcula estadísticas a partir del historial. |
| `historial_global.csv` | Almacena los registros de consultas meteorológicas. |
| `usuarios_simulados.csv` | Almacena los usuarios registrados y sus credenciales simuladas. |
| `.env` | Almacena la API Key de forma privada. |
| `.gitignore` | Evita que archivos privados y temporales se suban a GitHub. |

## 6. Consideraciones importantes

- Es necesario contar con conexión a Internet para consultar el clima.
- La API Key debe estar correctamente configurada para utilizar las consultas meteorológicas.
- Los archivos CSV deben encontrarse en la carpeta principal del proyecto.
- El archivo `.env` no debe compartirse ni publicarse.
- Los registros del historial se conservan en el archivo CSV y permiten calcular estadísticas sobre las consultas realizadas.

---

**GuardianClima ITBA**  
Proyecto desarrollado en Python.
Proyecto integrador de Tecnología - Aplicación climática
