import matplotlib.pyplot as plt
import numpy as np

from configuracion import CANTIDAD_INTERVALOS


def graficar_uniformes(muestra: np.ndarray) -> None:
    figura, eje = plt.subplots()
    eje.hist(muestra, bins=CANTIDAD_INTERVALOS, range=(0, 1), density=True,
             edgecolor="black")
    eje.set(title="Distribución uniforme U(0,1)", xlabel="U", ylabel="Densidad")
    figura.tight_layout()
    plt.show()


def graficar_exponencial(muestra: np.ndarray, valores: np.ndarray,
                         densidad: np.ndarray, tasa: float) -> None:
    figura, eje = plt.subplots()
    eje.hist(muestra, bins=CANTIDAD_INTERVALOS, density=True,
             alpha=0.65, label="Muestra experimental")
    eje.plot(valores, densidad, label="Densidad teórica")
    eje.set(title=f"Distribución exponencial (λ = {tasa})",
            xlabel="X", ylabel="Densidad")
    eje.legend()
    figura.tight_layout()
    plt.show()


def graficar_comparacion(muestras: dict[float, np.ndarray]) -> None:
    figura, eje = plt.subplots()
    maximo = max(muestra.max() for muestra in muestras.values())
    intervalos = np.linspace(0, maximo, CANTIDAD_INTERVALOS + 1)
    for tasa, muestra in muestras.items():
        eje.hist(muestra, bins=intervalos, density=True, histtype="step",
                 linewidth=1.8, label=f"λ = {tasa}")
    eje.set(title="Comparación de distribuciones exponenciales",
            xlabel="X", ylabel="Densidad")
    eje.legend()
    figura.tight_layout()
    plt.show()
