mppt_phocos = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False
    }
}

# Control numérico de 2 intentos para probar consultas
for intento in range(2):
    direccion = input(
        "\nIngrese la dirección a consultar (ej: 0x10): "
    )

    # Búsqueda segura con .get()
    registro = mppt_phocos.get(direccion)

    if registro:
        print(f"-> Registro {direccion}: {registro}")
    else:
        print(
            f"-> Error: La dirección '{direccion}' "
            "no existe en memoria."
        )