# Tarea 2 - Sistema de bombeo hidroeléctrico
# Sensor ultrasónico Microsonic - Escenario 3

nivel = 10
monitoreo = True
muestras = 0
max_muestras = 10

while monitoreo and muestras < max_muestras:

    if nivel == 0 or nivel == 100:
        print("ERROR: Falla de lectura del sensor")
        monitoreo = False

    elif nivel < 15:
        print("Control: Bomba encendida - Nivel bajo")
        nivel += 5

    elif 15 <= nivel <= 85:
        print("Control: Operación hidráulica normal")
        nivel += 2

    else:
        print("Control: Bomba apagada - Tanque lleno")
        nivel -= 4

    muestras += 1

print("Fin de la prueba de monitoreo")
print("Nivel final:", nivel)
print("Muestras ejecutadas:", muestras)
