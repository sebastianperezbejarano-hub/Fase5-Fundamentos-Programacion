
# Programa: Evaluacion del compromiso de clientes
# Fase 5 - Fundamentos de Programacion
# Problema 1
# jhoan sebastian perez bejarano

# Matriz de sesiones de los clientes
# Formato: [ID, duracion en segundos, numero de clics]

sesiones = [
    ["C001", 250, 12],
    ["C002", 40, 2],
    ["C003", 120, 5],
    ["C004", 200, 6],
    ["C005", 45, 10]
]


# Funcion para clasificar el compromiso de cada sesion
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# Recorrido de la matriz y generacion del informe
print("========================================")
print("   INFORME DE COMPROMISO DE CLIENTES")
print("========================================")

for sesion in sesiones:

    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print(f"Cliente: {id_cliente} | Clasificacion: {clasificacion}")

print("========================================")
print("Evaluacion finalizada.")
