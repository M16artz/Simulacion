"""Experimento Monte Carlo de estimación del número pi."""

import math
from time import perf_counter
from dataclasses import dataclass

from generador import GeneradorCongruencial, SEMILLA


@dataclass(frozen=True)
class Resultado:
    cantidad_puntos: int
    puntos_dentro: int
    pi_estimado: float
    error_absoluto: float
    tiempo_segundos: float


def estimar_pi(cantidad_puntos: int, semilla: int = SEMILLA) -> Resultado:
    if cantidad_puntos <= 0:
        raise ValueError("La cantidad de puntos debe ser positiva")

    generador = GeneradorCongruencial(semilla)
    dentro = 0
    inicio = perf_counter()

    for _ in range(cantidad_puntos):
        x = generador.siguiente()
        y = generador.siguiente()
        if x * x + y * y <= 1.0:
            dentro += 1

    duracion = perf_counter() - inicio
    estimacion = 4 * dentro / cantidad_puntos
    return Resultado(cantidad_puntos, dentro, estimacion,
                     abs(math.pi - estimacion), duracion)
