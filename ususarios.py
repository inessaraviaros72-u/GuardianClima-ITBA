
import csv
import os
import secrets
import string

ARCHIVO_USUARIOS = "usuarios_simulados.csv"
ENCABEZADOS_USUARIOS = ["username", "password_simulada"]


def asegurar_archivo_usuarios(ruta: str = ARCHIVO_USUARIOS) -> None:
    """Crea el CSV de usuarios con sus encabezados si aún no existe."""
    if not os.path.exists(ruta):
        with open(ruta, mode="w", newline="", encoding="utf-8") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(ENCABEZADOS_USUARIOS)


def cargar_usuarios(ruta: str = ARCHIVO_USUARIOS) -> dict[str, str]:
    """Lee usuarios_simulados.csv y devuelve un diccionario {username: password}."""
    asegurar_archivo_usuarios(ruta)
    usuarios: dict[str, str] = {}
    try:
        with open(ruta, mode="r", newline="", encoding="utf-8") as archivo:
            lector = csv.DictReader(archivo)
            for fila in lector:
                usuario = (fila.get("username") or "").strip()
                clave = fila.get("password_simulada") or ""
                if usuario:
                    usuarios[usuario] = clave
    except OSError as exc:
        print(f"Error al leer {ruta}: {exc}")
    return usuarios


def guardar_usuario(
    username: str, password: str, ruta: str = ARCHIVO_USUARIOS
) -> bool:
    """Agrega un nuevo usuario al final de usuarios_simulados.csv."""
    asegurar_archivo_usuarios(ruta)
    try:
        with open(ruta, mode="a", newline="", encoding="utf-8") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow([username, password])
        return True
    except OSError as exc:
        print(f"Error al guardar el usuario en {ruta}: {exc}")
        return False


def validar_contrasena(password: str) -> tuple[bool, list[str]]:
    """
    Valida al menos 3 criterios de seguridad en la contraseña:
    1. Longitud mínima de 8 caracteres.
    2. Al menos una letra mayúscula.
    3. Al menos una letra minúscula.
    4. Al menos un número o carácter especial.
    Devuelve (es_valida, lista_de_reglas_incumplidas).
    """
    errores: list[str] = []

    if len(password) < 8:
        errores.append("tener al menos 8 caracteres")
    if not any(c.isupper() for c in password):
        errores.append("incluir al menos una letra mayúscula")
    if not any(c.islower() for c in password):
        errores.append("incluir al menos una letra minúscula")
    if not any(c.isdigit() or not c.isalnum() for c in password):
        errores.append("incluir al menos un número o símbolo especial (ej. !, @, #, $)")

    return len(errores) == 0, errores

def generar_contrasena_segura():
    caracteres = string.ascii_letters + string.digits + "!@#$%&*"

    contrasena = [
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.digits),
        secrets.choice("!@#$%&*")
    ]

    contrasena += [
        secrets.choice(caracteres) for _ in range(10)
    ]

    secrets.SystemRandom().shuffle(contrasena)

    return "".join(contrasena)
def iniciar_sesion() -> str | None:
    """
    Flujo de inicio de sesión.
    Devuelve el username si las credenciales son válidas, o None si el usuario vuelve atrás.
    """
    print("\n--- INICIAR SESIÓN ---")
    while True:
        usuarios = cargar_usuarios()
        username = input("Nombre de usuario: ").strip()
        password = input("Contraseña: ")

        if username in usuarios and usuarios[username] == password:
            print(f"\n¡Bienvenido/a nuevamente, {username}!")
            return username

        print("Usuario o contraseña incorrectos.")
        opcion = input("¿Deseás reintentar? (s/n): ").strip().lower()
        if opcion != "s":
            return None


def registrar_usuario() -> str | None:
    """
    Flujo de registro con validación de usuario único y contraseña segura.
    """
    print("\n--- REGISTRAR NUEVO USUARIO ---")
    usuarios = cargar_usuarios()

    while True:
        username = input("Elegí un nombre de usuario (o '0' para volver): ").strip()
        if username == "0":
            return None
        if not username or "," in username:
            print("El usuario no puede estar vacío ni contener comas.")
            continue
        if username in usuarios:
            print(f"El usuario '{username}' ya existe. Por favor, elegí otro.")
            continue
        break

    print(
        "\nTu contraseña debe cumplir con los siguientes criterios:\n"
        "  - Mínimo 8 caracteres\n"
        "  - Al menos una mayúscula y una minúscula\n"
        "  - Al menos un número o símbolo especial"
    )

    contrasena_sugerida = generar_contrasena_segura()
    print(f"\nTe recomendamos esta contraseña segura: {contrasena_sugerida}")
    usar_sugerida = input("¿Querés utilizarla? (s/n): ").strip().lower()

    if usar_sugerida == "s":
        password = contrasena_sugerida
    else:
        password = input("\nIngresá tu propia contraseña (o '0' para volver): ")
        if password == "0":
            return None

    while True:
        es_valida, reglas_incumplidas = validar_contrasena(password)

        if es_valida:
            if guardar_usuario(username, password):
                print(
                    f"\n¡Registro exitoso! Sesión iniciada automáticamente como '{username}'."
                )
                return username
            return None

        faltantes = ", ".join(reglas_incumplidas)
        print(f"\nTu contraseña no cumple con: {faltantes}.")
        password = input("Ingresá otra contraseña (o '0' para volver): ")
        if password == "0":
            return None


def menu_acceso() -> str | None:
    """
    Muestra el Menú de Acceso (Pre-Login).
    Devuelve el username autenticado para pasar al Menú Principal, o None para salir.
    """
    asegurar_archivo_usuarios()
    while True:
        print("\n========================================")
        print("      GUARDIANCLIMA ITBA - ACCESO       ")
        print("========================================")
        print("1. Iniciar sesión")
        print("2. Registrar nuevo usuario")
        print("3. Salir de la aplicación")

        opcion = input("Seleccioná una opción (1-3): ").strip()

        if opcion == "1":
            usuario = iniciar_sesion()
            if usuario:
                return usuario
        elif opcion == "2":
            usuario = registrar_usuario()
            if usuario:
                return usuario
        elif opcion == "3":
            print("Saliendo de GuardianClima ITBA. ¡Hasta pronto!")
            return None
        else:
            print("Opción inválida. Por favor, ingresá 1, 2 o 3.")


if __name__ == "__main__":
    usuario_logueado = menu_acceso()
    if usuario_logueado:
        print(f"[Prueba] Pasando al Menú Principal como: {usuario_logueado}")
