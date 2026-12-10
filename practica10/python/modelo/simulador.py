"""Punto de entrada al modelo de simulación."""
from dataclasses import dataclass

from modelo import parametros
from modelo.convergencia import estudiar
from modelo.distribucion import crear_distribuciones
from modelo.generador_lcg import GeneradorLCG
from modelo.histograma import histograma_de
from modelo.muestra import Muestra


@dataclass
class ResultadoSimulacion:
    n: int
    semilla: int
    intervalos: int
    tamanos_convergencia: tuple
    repeticiones: int
    distribuciones: list
    muestras: list
    histogramas: list
    convergencia: list


class Simulador:
    ErrorConfiguracion = parametros.ErrorConfiguracion

    def __init__(self, configuracion=parametros):
        self.configuracion = configuracion

    def ejecutar(self):
        p = self.configuracion
        p.validar()
        distribuciones = crear_distribuciones(p)
        constantes_lcg = (p.LCG_A, p.LCG_C, p.LCG_M, p.SEMILLA)

        muestras = []
        histogramas = []
        for distribucion in distribuciones:
            # Cada distribución empieza con la misma semilla.
            generador = GeneradorLCG(*constantes_lcg)
            muestra = Muestra(distribucion, p.N, generador)
            muestras.append(muestra)
            histogramas.append(histograma_de(muestra, p.INTERVALOS))

        tamanos = tuple(p.TAMANOS_CONVERGENCIA)
        convergencia = estudiar(distribuciones, tamanos, p.REPETICIONES, *constantes_lcg)
        return ResultadoSimulacion(
            n=p.N, semilla=p.SEMILLA, intervalos=p.INTERVALOS,
            tamanos_convergencia=tamanos, repeticiones=p.REPETICIONES,
            distribuciones=distribuciones, muestras=muestras,
            histogramas=histogramas, convergencia=convergencia,
        )
