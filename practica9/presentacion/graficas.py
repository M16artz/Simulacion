from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
from configuracion import INTERVALOS
from dominio.aceptacion_rechazo import Resultado
from dominio.distribuciones import densidad_objetivo


def graficar_resultados(resultados: list[Resultado], destino: Path) -> None:
    constante = resultados[0].constante
    eje = np.linspace(0, 1, 300)
    figura, ejes = plt.subplots(len(resultados), 2, figsize=(10, 10))
    for resultado, (histograma, dispersion) in zip(resultados, ejes):
        x, u, aceptados = resultado.candidatos, resultado.uniformes, resultado.aceptados
        histograma.hist(x[aceptados], bins=INTERVALOS, range=(0, 1), density=True,
                        alpha=0.65, label="Aceptados")
        histograma.plot(eje, densidad_objetivo(eje, constante), label="Densidad teórica")
        histograma.set(xlabel="X", ylabel="Densidad", title=f"N = {len(x)}")
        histograma.legend()
        dispersion.scatter(x[~aceptados], u[~aceptados], s=2, alpha=.4, label="Rechazados")
        dispersion.scatter(x[aceptados], u[aceptados], s=2, alpha=.4, label="Aceptados")
        dispersion.plot(eje, eje ** (constante-1), color="black", label="Criterio")
        dispersion.set(xlabel="X", ylabel="U", xlim=(0, 1), ylim=(0, 1))
        dispersion.legend(loc="upper left", markerscale=3)
    figura.tight_layout()
    figura.savefig(destino / f"aceptacion_m{constante}.png", dpi=160)
    plt.close(figura)
