from dataclasses import dataclass
import numpy as np
from dominio.distribuciones import razon_aceptacion


@dataclass
class Resultado:
    constante: int
    candidatos: np.ndarray
    uniformes: np.ndarray
    aceptados: np.ndarray

    @property
    def cantidad_aceptados(self) -> int:
        return int(self.aceptados.sum())

    @property
    def cantidad_rechazados(self) -> int:
        return len(self.candidatos) - self.cantidad_aceptados

    @property
    def eficiencia(self) -> float:
        return 100 * self.cantidad_aceptados / len(self.candidatos)


def aceptacion_rechazo(cantidad: int, constante: int,
                       generador: np.random.Generator) -> Resultado:
    candidatos = np.empty(cantidad)
    uniformes = np.empty(cantidad)
    aceptados = np.zeros(cantidad, dtype=bool)
    for indice in range(cantidad):
        x = generador.random()
        u = generador.random()
        candidatos[indice] = x
        uniformes[indice] = u
        aceptados[indice] = u <= razon_aceptacion(x, constante)
    return Resultado(constante, candidatos, uniformes, aceptados)
