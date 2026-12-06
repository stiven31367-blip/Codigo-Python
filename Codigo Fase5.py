
# Problema 1 - Evaluación del nivel de compromiso de clientes
#Estudiante Sneyder Stiven Casilima Aguirre 1118365758
# Matriz con los datos de las sesiones:
# [ID del cliente, Duración en segundos, Número de clics]

sesiones = [
    [1001, 240, 12],
    [1002, 45, 10],
    [1003, 200, 2],
    [1004, 120, 5],
    [1005, 180, 8],
    [1006, 50, 2]
]


# Función para calcular el nivel de compromiso
def calcular_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# Programa principal
print("==========================================")
print(" INFORME DE COMPROMISO DE LOS CLIENTES")
print("==========================================")

print("ID DEL CLIENTE       NIVEL DE COMPROMISO")
print("------------------------------------------")

# Recorrer la matriz y clasificar cada sesión
for sesion in sesiones:

    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    nivel = calcular_compromiso(duracion, clics)

    print(f"{id_cliente:<20} {nivel}")

print("==========================================")
print("          FIN DEL INFORME")
print("==========================================")