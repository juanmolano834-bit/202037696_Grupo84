
#Escenario 1: Sensor de Calidad de Aire Industrial (Sensor BME680 - Protocolo I2C)
#William Antonio Rios Castillo


mapa_bme680 = {
    "0x60": {"status": True, "calib_val": 12, "limit": 100},
    "0x61": {"status": True, "calib_val": 55, "limit": 200},  # Se corrigió la coma faltante y el formato de diccionario
    "0x62": {"status": False, "calib_val": 88, "limit": 90}   # Se corrigió el anidamiento de las llaves
}
