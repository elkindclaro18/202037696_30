
# Tarea 3 - Consulta segura de registros BME680
# Escenario 1

mapa_bme680 = {
    "0x60": {
        "status": True,
        "calib_val": 12,
        "limit": 100
    },
    "0x61": {
        "status": True,
        "calib_val": 55,
        "limit": 200
    },
    "0x62": {
        "status": False,
        "calib_val": 88,
        "limit": 90
    }
}

MAX_CONSULTAS = 5


def consultar_registro(busqueda):
    busqueda = busqueda.strip().lower()

    # Buscar por direccion hexadecimal
    registro = mapa_bme680.get(busqueda)

    if registro is not None:
        print(f"\nRegistro encontrado: {busqueda.upper()}")
        for parametro, valor in registro.items():
            print(f"{parametro}: {valor}")
        return

    # Buscar por nombre de parametro
    encontrado = False

    for direccion, datos in mapa_bme680.items():
        if busqueda in datos:
            print(f"\nRegistro: {direccion.upper()}")
            print(f"{busqueda}: {datos.get(busqueda)}")
            encontrado = True

    if not encontrado:
        print("\nError controlado: registro o parametro no encontrado.")


print("CONSULTA DE REGISTROS DEL SENSOR BME680")
print("Direcciones: 0x60, 0x61, 0x62")
print("Parametros: status, calib_val, limit")
print(f"Limite de consultas: {MAX_CONSULTAS}")

contador = 0

while contador < MAX_CONSULTAS:
    busqueda = input(
        "\nIngrese una direccion o parametro (o escriba salir): "
    ).strip()

    if busqueda.lower() == "salir":
        print("Programa finalizado.")
        break

    consultar_registro(busqueda)
    contador += 1

if contador == MAX_CONSULTAS:
    print("\nSe alcanzo el limite de consultas permitidas.")
