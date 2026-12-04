# ESCENARIO 2: Dosificación de Presión en Red de Gas Natural
# Código corregido y optimizado para prueba de simulación
presion = 1.0 # Presión inicial de prueba en Bar
print("--- INICIO DE MONITOREO DE PRESIÓN EN RED DE GAS ---")
for lectura in range(10):
print(f"Lectura {lectura + 1}: Presión actual = {presion:.1f} Bar")
if presion >= 6.0:
print("CRÍTICO: Ruptura inminente. Abortar.")
break
elif presion < 2.0:
print("Acción: Inyectando presión a la red")
presion += 0.5
elif presion >= 2.0 and presion <= 4.5:
print("Acción: Flujo nominal estabilizado")
presion += 0.1
else:
print("Acción: Purga de emergencia abierta")
presion -= 0.8
print("--- FIN DEL MONITOREO DE PRESIÓN ---")