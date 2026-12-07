import csv

def leer_usuarios():
    with open("usuarios_simulados.csv", "r", newline="", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)
        usuarios = list(lector)

    return usuarios


def iniciar_sesion():
    usuarios = leer_usuarios()

    while True:
        nombre = input("Ingresá tu nombre de usuario: ")
        contraseña = input("Ingresá tu contraseña: ")

        for usuario in usuarios:
            if usuario["username"] == nombre and usuario["password_simulada"] == contraseña:
                print("¡Inicio de sesión exitoso!")
                return nombre

        print("Usuario o contraseña incorrectos. Intentá nuevamente.\n")