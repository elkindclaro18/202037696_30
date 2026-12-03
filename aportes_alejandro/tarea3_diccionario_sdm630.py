
# TAREA 3: Mapeo de Datasheets a Diccionarios
# Escenario 4: Analizador Eastron SDM630

power_sdm = {
    "0x00": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250
    },
    "0x06": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100
    },
    "0x46": {
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52
    }
}

print("--- SISTEMA DE CONSULTA EASTRON SDM630 ---")

intentos = 0
max_intentos = 3

while intentos < max_intentos:
    direccion = input(
        "\nIngrese la dirección hexadecimal del registro: "
    ).strip()

    resultado = power_sdm.get(direccion)

    if resultado is not None:
        print("\nRegistro encontrado:")
        print(f"Dirección: {direccion}")
        print(f"Fase: {resultado['phase']}")
        print(f"Formato: {resultado['data_format']}")
        print(
            f"Umbral de alarma: "
            f"{resultado['alarm_threshold']}"
        )
        break

    intentos += 1
    print("Error: Dirección de registro no encontrada.")
    print(f"Intentos restantes: {max_intentos - intentos}")

if intentos == max_intentos:
    print("\nLímite de intentos superado.")

print("\n--- CONSULTA FINALIZADA ---")
