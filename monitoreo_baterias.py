# TAREA 2: SIMULACIÓN DE LÓGICA DE CONTROL
# Escenario 5: Gestión de Voltaje en Banco de Baterías
# de Nodo UNAD (Sensor INA219)

# Inicialización de variables de estado
chequeo_baterias = True
voltios = 20.0  # Lectura inicial del sensor INA219 (Modo Descarga)

print("--- INICIANDO SISTEMA DE MONITOREO DE BATERÍAS (INA219) ---")

# Bucle continuo de control de seguridad
while chequeo_baterias:
    if voltios > 30:
        print(
            f"[{voltios:.1f} V] -> PELIGRO: "
            "Sobretensión extrema. Fusible abierto."
        )
        chequeo_baterias = False  # Detiene el bucle por seguridad

    elif voltios < 21:
        print(
            f"[{voltios:.1f} V] -> Protección: "
            "Desconexión de carga por descarga."
        )
        voltios += 1.0  # Recuperación simulada del voltaje

    elif voltios >= 21 and voltios <= 27.5:
        print(
            f"[{voltios:.1f} V] -> Protección: "
            "Sistema operativo en flotación."
        )
        voltios += 0.2  # Incremento gradual en rango seguro

    else:
        print(
            f"[{voltios:.1f} V] -> Protección: "
            "Disipador térmico activado."
        )
        voltios -= 1.5  # Disipación por tensión alta

print("--- SISTEMA DETENIDO: CONTROL DE SEGURIDAD EJECUTADO ---")