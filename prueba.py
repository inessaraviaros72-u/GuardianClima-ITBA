from clima import consultar_clima
from historial import guardar_consulta

print("INICIANDO PRUEBA DEL HISTORIAL")

datos = consultar_clima("San Salvador de Jujuy")

if datos:
    print("Clima obtenido correctamente")

    guardar_consulta("usuario_prueba", datos)

    print("CONSULTA GUARDADA")
else:
    print("No se pudo obtener el clima")