import time  # Importa la librería para simular la frecuencia de muestreo del sensor

print("--- INICIO DE MONITOREO DE NIVEL (SENSOR MICROSONIC) ---")
nivel = 10     # Nivel inicial del tanque en porcentaje (%)
muestras_totales = 8  # Límite de ciclos de muestreo para evitar bucle infinito

# Estructura iterativa limitada para simular un proceso controlado y finito
for ciclo in range(1, muestras_totales + 1):
    print(f"\n[Muestra {ciclo}] Evaluando eco del transductor...")
    
    # 1. Validación de restricciones críticas del sensor (Zona muerta o pérdida de eco)
    if nivel <= 0 or nivel >= 100:
        print("ERROR: Falla de lectura del sensor (Límite físico o zona muerta alcanzada).")
        print("-> Sistema detenido por seguridad.")
        break  # Rompe el ciclo inmediatamente ante una falla crítica de hardware
        
    # 2. Evaluación de nivel bajo crítico
    elif nivel < 15:
        print("Control: Bomba encendida - Nivel bajo detectado.")
        nivel += 5  # La bomba inyecta líquido, aumentando el nivel
        
    # 3. Evaluación de operación normal en el rango establecido
    elif 15 <= nivel <= 85:
        print("Control: Operación hidráulica normal.")
        nivel += 12  # El nivel varía de forma fluida en condiciones normales
        
    # 4. Evaluación de nivel alto o tanque lleno
    else:
        print("Control: Bomba apagada - Tanque lleno detectado.")
        nivel -= 8   # Se detiene el llenado y desciende el nivel
        
    # Simula el tiempo de respuesta o frecuencia de muestreo del datasheet
    time.sleep(1)

print("\n--- CICLO DE MONITOREO FINALIZADO LIMPIAMENTE ---")