import time  # Simula la frecuencia de muestreo del sensor

print("--- INICIO DE MONITOREO DE NIVEL (SENSOR MICROSONIC) ---")

nivel = 10
muestras_totales = 8  # Límite de ciclos de muestreo

# Estructura iterativa limitada para simular un proceso controlado
for ciclo in range(1, muestras_totales + 1):
    print(f"\n[Muestra {ciclo}] Evaluando eco del transductor...")

    # 1. Validación de restricciones críticas del sensor
    if nivel <= 0 or nivel >= 100:
        print(
            "ERROR: Falla de lectura del sensor "
            "(Límite físico o zona muerta alcanzada)."
        )
        print("-> Sistema detenido por seguridad.")
        break

    # 2. Evaluación de nivel bajo crítico
    elif nivel < 15:
        print("Control: Bomba encendida - Nivel bajo detectado.")
        nivel += 5  # La bomba aumenta el nivel

    # 3. Evaluación de operación normal
    elif 15 <= nivel <= 85:
        print("Control: Operación hidráulica normal.")
        nivel += 12  # Variación del nivel en condiciones normales

    # 4. Evaluación de nivel alto o tanque lleno
    else:
        print("Control: Bomba apagada - Tanque lleno detectado.")
        nivel -= 8  # Disminución del nivel

    # Simula el tiempo de respuesta del sensor
    time.sleep(1)

print("\n--- CICLO DE MONITOREO FINALIZADO LIMPIAMENTE ---")