import numpy as np


def transformada_inversa(uniformes: np.ndarray, tasa: float) -> np.ndarray:
    if tasa <= 0:
        raise ValueError("La tasa lambda debe ser mayor que cero.")
    return -np.log1p(-uniformes) / tasa


def densidad_exponencial(valores: np.ndarray, tasa: float) -> np.ndarray:
    return tasa * np.exp(-tasa * valores)
