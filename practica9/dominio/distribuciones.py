def densidad_objetivo(x, constante: int):
    return constante * x ** (constante - 1)


def densidad_propuesta(x):
    return 1.0


def razon_aceptacion(x: float, constante: int) -> float:
    return densidad_objetivo(x, constante) / (constante * densidad_propuesta(x))
