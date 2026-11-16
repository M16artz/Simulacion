"""Generador congruencial lineal compartido conceptualmente con Java."""

MULTIPLICADOR = 1_664_525
INCREMENTO = 1_013_904_223
MODULO = 2**32
SEMILLA = 12_345


class GeneradorCongruencial:
    def __init__(self, semilla: int = SEMILLA):
        self.estado = semilla % MODULO

    def siguiente(self) -> float:
        self.estado = (MULTIPLICADOR * self.estado + INCREMENTO) % MODULO
        return self.estado / MODULO
