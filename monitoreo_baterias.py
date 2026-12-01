# TAREA 2: SIMULACIÓN DE LÓGICA DE CONTROL
# Escenario 5: Gestión de Voltaje en Banco de Baterías de Nodo UNAD (Sensor INA219)

# Inicialización de variables de estado para la simulación
chequeo_baterias = True
voltios = 20.0  # Lectura inicial de prueba del sensor INA219 (Modo Descarga)

print("--- INICIANDO SISTEMA DE MONITOREO DE BATERÍAS (INA219) ---")

# Bucle continuo de control de seguridad
while chequeo_baterias:
    if voltios > 30:
        print(f"[{voltios:.1f} V] -> PELIGRO: Sobretensión extrema. Fusible abierto.")
        chequeo_baterias = False  # Bandera de parada crítica para romper el bucle
    elif voltios < 21:
        print(f"[{voltios:.1f} V] -> Protección: Desconexión de carga por descarga.")
        voltios += 1.0  # Simulación de recuperación de voltaje por carga
    elif voltios >= 21 and voltios <= 27.5:
        print(f"[{voltios:.1f} V] -> Protección: Sistema operativo en flotación.")
        voltios += 0.2  # Incremento gradual en rango seguro
    else:
        print(f"[{voltios:.1f} V] -> Protección: Disipador térmico activado.")
        voltios -= 1.5  # Enfriamiento/disipación por tensión alta (> 27.5 V)

print("--- SISTEMA DETENIDO: CONTROL DE SEGURIDAD EJECUTADO ---")