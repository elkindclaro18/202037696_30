# -*- coding: utf-8 -*-
"""Sistema Integrado de Monitoreo Industrial y Optimizacion CPU.

Universidad Nacional Abierta y a Distancia (UNAD)
Curso: Lenguaje de Programacion (202037696) - Grupo 30
Autores: Elkin Claro, Jhan, Alejandro y Deyner.

Integra el mapeo de registros de sensores industriales, la logica de
control de procesos y el filtrado optimizado de alertas de CPU.
"""

import time

MAX_CONSULTAS = 3

# Diccionario unificado de registros industriales (Tareas 3 de los 4 autores)
REGISTROS_INDUSTRIALES = {
    "0x10": {
        "equipo": "Phocos MPPT (INA219 - Elkin)",
        "parametro": "PV_ARRAY",
        "valor_limite": 150.0,
        "unidad": "V",
        "activo": True,
    },
    "0x60": {
        "equipo": "Sensor Ambiental (BME680 - Jhan)",
        "parametro": "CALIB_VAL",
        "valor_limite": 100.0,
        "unidad": "hPa",
        "activo": True,
    },
    "0x00": {
        "equipo": "Analizador Electrico (Eastron SDM630 - Alejandro)",
        "parametro": "FASE_L1",
        "valor_limite": 250.0,
        "unidad": "V",
        "activo": True,
    },
    "0x01": {
        "equipo": "Medidor Ultrasonico (TUF-2000M - Deyner)",
        "parametro": "CAUDAL_HOLDING",
        "valor_limite": 18.0,
        "unidad": "m3/h",
        "activo": True,
    },
}


def consultar_registro_seguro():
    """Consulta direcciones hexadecimales usando .get() sin KeyError."""
    print("\n--- MODULO 1: CONSULTA SEGURA DE REGISTROS ---")
    print("Direcciones disponibles: 0x10, 0x60, 0x00, 0x01")
    intentos = 0

    while intentos < MAX_CONSULTAS:
        direccion = input("Ingrese direccion hexadecimal: ").strip().lower()
        registro = REGISTROS_INDUSTRIALES.get(direccion)

        if registro is not None:
            print(f" -> Equipo: {registro['equipo']}")
            print(f" -> Parametro: {registro['parametro']}")
            print(
                f" -> Limite seguro: {registro['valor_limite']} "
                f"{registro['unidad']}"
            )
            return

        intentos += 1
        restantes = MAX_CONSULTAS - intentos
        print(f"Error: Direccion no encontrada. Intentos: {restantes}")

    print("Alerta: Limite de intentos superado.")


def ejecutar_control_procesos():
    """Ejecuta la logica de control de los cuatro escenarios (Tareas 2)."""
    print("\n--- MODULO 2: LAZOS DE CONTROL DE PROCESOS ---")

    # 1. Control de voltaje en banco de baterias INA219 (Elkin)
    voltios = 19.5
    while voltios <= 30.0:
        if voltios < 21.0:
            estado_bat = "Desconexion de carga por descarga"
        elif voltios <= 27.5:
            estado_bat = "Operativo en flotacion"
        else:
            estado_bat = "Disipador termico activado"
        voltios += 4.0
    print(f"[Elkin - INA219] Voltaje final: {voltios:.1f} V ({estado_bat})")

    # 2. Control hidroelectrico Microsonic (Jhan)
    nivel = 10
    for _ in range(5):
        if nivel < 15:
            nivel += 5
        elif nivel <= 85:
            nivel += 2
        else:
            nivel -= 4
    print(f"[Jhan - Microsonic] Nivel estabilizado: {nivel}%")

    # 3. Control de flujo en destiladora de bioetanol (Alejandro)
    caudal = 11.0
    for _ in range(4):
        if caudal < 12.0:
            caudal += 1.5
        elif caudal <= 18.0:
            caudal += 0.1
        else:
            caudal -= 2.0
    print(f"[Alejandro - Destiladora] Caudal ajustado: {caudal:.1f} L/min")

    # 4. Dosificacion de presion en red de gas natural (Deyner)
    presion = 1.0
    for _ in range(4):
        if presion < 2.0:
            presion += 0.5
        elif presion <= 4.5:
            presion += 0.1
        else:
            presion -= 0.8
    print(f"[Deyner - Red Gas] Presion de linea: {presion:.1f} Bar")


def procesar_alertas_optimizado(lecturas_corriente, umbral_max=15.0):
    """Filtra alertas de sobrecorriente usando comprension de listas (T4)."""
    inicio_cpu = time.perf_counter()
    alertas = [val for val in lecturas_corriente if val > umbral_max]
    tiempo_us = (time.perf_counter() - inicio_cpu) * 1_000_000
    return alertas, tiempo_us


def main():
    """Punto de entrada principal del sistema integrado del Grupo 30."""
    print("============================================================")
    print("   SISTEMA INTEGRADO DE MONITOREO INDUSTRIAL - GRUPO 30")
    print("============================================================")

    consultar_registro_seguro()
    ejecutar_control_procesos()

    print("\n--- MODULO 3: PROCESAMIENTO OPTIMIZADO DE CPU (TAREA 4) ---")
    muestras_planta = [12.4, 16.8, 14.1, 19.5, 11.0, 17.3, 15.0, 21.2]
    alertas_detectadas, duracion_us = procesar_alertas_optimizado(
        muestras_planta
    )
    print(f"Alertas de sobrecorriente (>15.0 A): {alertas_detectadas}")
    print(f"Tiempo de ejecucion en CPU: {duracion_us:.2f} us")
    print("============================================================")


if __name__ == "__main__":
    main()