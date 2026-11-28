"""
Fundamentos de Programación (213022) - Fase 5 Evaluación Final POA
Problema 1: Nivel de compromiso de sesiones de clientes en una plataforma digital.

Formato de cada fila de la matriz:
[ID del Cliente, Duración de la sesión (segundos), Número de clics]
"""

# ---------------------------------------------------------------
# Constantes de la lógica de negocio
# ---------------------------------------------------------------
DURACION_ALTA = 180   # segundos
CLICS_ALTOS = 8
DURACION_BAJA = 60    # segundos
CLICS_BAJOS = 3


def clasificar_compromiso(duracion, clics):
    """Retorna 'Alto', 'Bajo' o 'Medio' según la duración y los clics."""
    if duracion > DURACION_ALTA and clics > CLICS_ALTOS:
        return "Alto"
    elif duracion < DURACION_BAJA or clics < CLICS_BAJOS:
        return "Bajo"
    else:
        return "Medio"


def generar_informe(sesiones):
    """Recorre la matriz y retorna una lista [ID, clasificación] por sesión."""
    informe = []
    for fila in sesiones:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]
        informe.append([id_cliente, clasificar_compromiso(duracion, clics)])
    return informe


def mostrar_informe(informe):
    """Imprime el informe con el ID del cliente y su clasificación final."""
    print("=" * 40)
    print("   INFORME DE NIVEL DE COMPROMISO")
    print("=" * 40)
    print(f"{'ID Cliente':<15}{'Compromiso':<15}")
    print("-" * 40)
    for id_cliente, nivel in informe:
        print(f"{id_cliente:<15}{nivel:<15}")
    print("=" * 40)


def main():
    # Matriz inicial: [ID del Cliente, Duración (s), Número de clics]
    sesiones = [
        [101, 200, 10],
        [102, 45, 12],
        [103, 120, 5],
        [104, 300, 2],
        [105, 90, 9],
        [106, 181, 9],
        [107, 180, 8],
    ]
    informe = generar_informe(sesiones)
    mostrar_informe(informe)


if __name__ == "__main__":
    main()
