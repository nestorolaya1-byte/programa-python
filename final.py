"""
Fase 5 - Evaluación Final POA
Problema 1: Evaluación del nivel de compromiso de sesiones en una plataforma digital.
Autor: Nestor Julian Olaya
"""


def clasificar_compromiso(duracion_seg: float, clics: int) -> str:
    """
    Calcula el nivel de compromiso de una sesión según su duración (en segundos)
    y el número de clics realizados.
    """
    if duracion_seg > 180 and clics > 8:
        return "Alto"
    elif duracion_seg < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe(sesiones: list) -> None:
    """
    Recorre la matriz de sesiones e imprime el ID del cliente y su clasificación.
    Formato de cada fila: [id_cliente, duracion_segundos, clics]
    """
    print("=" * 42)
    print("INFORME DE COMPROMISO POR SESIÓN")
    print("=" * 42)
    print(f"{'ID Cliente':<15} {'Clasificación':<15}")
    print("-" * 42)

    for sesion in sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        clasificacion = clasificar_compromiso(duracion, clics)
        print(f"{str(id_cliente):<15} {clasificacion:<15}")

    print("=" * 42)


def main() -> None:
    # Matriz con al menos 5 sesiones: [ID del Cliente, Duración (s), Número de clics]
    matriz_sesiones = [
        ["CLI-001", 240, 14],  # Alto (>180s y >8 clics)
        ["CLI-002", 45, 5],    # Bajo (<60s)
        ["CLI-003", 120, 6],   # Medio
        ["CLI-004", 190, 2],   # Bajo (<3 clics)
        ["CLI-005", 180, 9],   # Medio (duración no es estrictamente >180)
        ["CLI-006", 95, 3],    # Medio (ni <60s ni <3 clics)
    ]

    generar_informe(matriz_sesiones)


if __name__ == "__main__":
    main()