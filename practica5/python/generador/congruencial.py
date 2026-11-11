"""Modelo matemático del generador congruencial lineal."""

MULTIPLICADOR = 1_664_525
INCREMENTO = 1_013_904_223
MODULO = 2**32
SEMILLA_INICIAL = 12_345
CANTIDAD_INICIAL = 10_000


def generar(cantidad: int, semilla: int = SEMILLA_INICIAL) -> list[tuple[int, int, float]]:
    """Devuelve (índice, Xn, Un), sin incluir X0 en las observaciones."""
    if cantidad < 1:
        raise ValueError("La cantidad debe ser mayor que cero.")
    if not 0 <= semilla < MODULO:
        raise ValueError(f"La semilla debe estar entre 0 y {MODULO - 1}.")

    estado = semilla
    observaciones = []
    for indice in range(1, cantidad + 1):
        estado = (MULTIPLICADOR * estado + INCREMENTO) % MODULO
        observaciones.append((indice, estado, estado / MODULO))
    return observaciones
