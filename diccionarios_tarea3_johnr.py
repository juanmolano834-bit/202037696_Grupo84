# John Rincon
# Colección original corregida y ampliada
# Diccionario anidado basado en el datasheet del TUF-2000M

modbus_tuf = {
    "0x0001": {
        "name": "Caudal Instantáneo",
        "data_format": "REAL4",
        "memory": "2 x 16 bits",
        "unit": "m3/h"
    },
    "0x0003": {
        "name": "Tasa de Flujo de Energía",
        "data_format": "REAL4",
        "memory": "2 x 16 bits",
        "unit": "GJ/h"
    },
    "0x0005": {
        "name": "Velocidad del Fluido",
        "data_format": "REAL4",
        "memory": "2 x 16 bits",
        "unit": "m/s"
    },
    "0x0009": {
        "name": "Totalizador Positivo",
        "data_format": "LONG",
        "memory": "2 x 16 bits",
        "unit": "Configurable"
    },
    "0x0021": {
        "name": "Temperatura Entrada (Inlet)",
        "data_format": "REAL4",
        "memory": "2 x 16 bits",
        "unit": "°C"
    },
    "0x0048": {
        "name": "Código de Error",
        "data_format": "INTEGER",
        "memory": "16 bits",
        "unit": "Bitfield"
    },
    "0x005C": {
        "name": "Calidad de Señal Ultrasónica",
        "data_format": "INTEGER",
        "memory": "16 bits",
        "unit": "0 - 99"
    }
}

# Control numérico para evitar desbordamientos
intentos = 0
limite_intentos = 3

print("--- Terminal de Consulta Modbus TUF-2000M ---")

# Ciclo de búsqueda controlado
while intentos < limite_intentos:
    # Solicitud de la dirección hexadecimal (4 dígitos)
    direccion = input(
        "\nIngrese la dirección hexadecimal "
        "(ej. 0x0001, 0x0005, 0x0048): "
    ).strip()

    # Uso del método seguro .get()
    registro = modbus_tuf.get(direccion)

    if registro:
        print(f"\nRegistro localizado en la dirección {direccion}:")
        print(f"  - Parámetro: {registro.get('name')}")
        print(f"  - Formato de dato: {registro.get('data_format')}")
        print(f"  - Espacio en memoria: {registro.get('memory')}")
        print(f"  - Unidad real: {registro.get('unit')}")
        break

    else:
        intentos += 1
        intentos_restantes = limite_intentos - intentos

        print(
            f"Error: Dirección '{direccion}' "
            "no encontrada en el mapa de memoria."
        )
        print(f"Intentos restantes: {intentos_restantes}")

if intentos == limite_intentos:
    print(
        "\nAlerta: Límite de intentos superado. "
        "Abortando ciclo de búsqueda."
    )