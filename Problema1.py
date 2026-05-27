# Problema 1 — Evaluador de compromiso de sesiones
# Formato de datos: [ID Cliente, Duracion (s), Eventos Clics]

# Datos iniciales
matriz_sesiones = [
    [1001, 210, 12],
    [1002, 45, 2],
    [1003, 130, 6],
    [1004, 195, 9],
    [1005, 55, 10],
    [1006, 300, 15],
    [1007, 80, 1]
]


def clasificar_compromiso(duracion, clics):
    """
    Clasifica el nivel de compromiso de una sesion.
    Parametros:
        duracion (int): Duracion en segundos.
        clics    (int): Numero de eventos clic.
    Retorna:
        str: "Alto", "Medio" o "Bajo"
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe(matriz):
    """Genera e imprime el informe de clasificacion."""
    print("=" * 40)
    print("  INFORME DE COMPROMISO DE SESIONES")
    print("=" * 40)
    print(f"{'ID Cliente':<12} {'Clasificacion':>12}")
    print("-" * 40)

    for fila in matriz:
        id_cliente = fila[0]
        duracion   = fila[1]
        clics      = fila[2]
        nivel      = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<12} {nivel:>12}")

    print("=" * 40)


# Punto de entrada
generar_informe(matriz_sesiones)