# Escenario 4: Control de Flujo en Destiladora de Bioetanol (Flujómetro Electromagnético) 
# Transductor XMLP010BC71F
# William Antonio Rios Castillo

Código corregido
temperatura = 100
sistema_activo = True
iteraciones = 0
max_iteraciones = 50

while sistema_activo and iteraciones < max_iteraciones:

    if temperatura > 130:
        print("ALERTA CRÍTICA: Parada de emergencia")
        sistema_activo = False

    elif temperatura < 115:
        print("Estado: Calentando autoclave")
        temperatura += 2

    elif 115 <= temperatura <= 121:
        print("Estado: Fase estable de esterilización")
        temperatura += 1

    else:
        print("Estado: Enfriamiento activo")
        temperatura -= 3

    iteraciones += 1

print("Proceso finalizado.")
print("Número de iteraciones:", iteraciones)
print("Temperatura final:", temperatura)

