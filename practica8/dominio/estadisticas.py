import numpy as np


def calcular_media(muestra: np.ndarray) -> float:
    return float(np.mean(muestra))


def calcular_varianza(muestra: np.ndarray) -> float:
    return float(np.var(muestra))


def calcular_error_porcentual(experimental: float, teorico: float) -> float:
    return abs(experimental - teorico) / teorico * 100


def comparar_estadisticas(muestra: np.ndarray, tasa: float) -> dict:
    media_teorica = 1 / tasa
    varianza_teorica = 1 / tasa**2
    media_experimental = calcular_media(muestra)
    varianza_experimental = calcular_varianza(muestra)

    return {
        "λ": tasa,
        "Media teórica": media_teorica,
        "Media experimental": media_experimental,
        "Varianza teórica": varianza_teorica,
        "Varianza experimental": varianza_experimental,
        "Error media (%)": calcular_error_porcentual(media_experimental, media_teorica),
        "Error varianza (%)": calcular_error_porcentual(varianza_experimental, varianza_teorica),
    }
