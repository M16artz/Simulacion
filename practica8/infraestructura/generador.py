import numpy as np


def generar_uniformes(cantidad: int) -> np.ndarray:
    generador = np.random.default_rng()
    uniformes = np.empty(cantidad)
    for indice in range(cantidad):
        valor = generador.random()
        while valor == 0:
            valor = generador.random()
        uniformes[indice] = valor
    return uniformes
