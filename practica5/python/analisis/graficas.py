"""Gráficas reproducibles de los resultados."""
from pathlib import Path


def graficar(datos: list, datos_otra_semilla: list, destino: Path, semilla: int, otra_semilla: int) -> None:
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError as error:
        raise RuntimeError("Instala matplotlib: python -m pip install -r python/requirements.txt") from error

    destino.mkdir(parents=True, exist_ok=True)
    indices = [fila[0] for fila in datos[:200]]
    valores = [fila[2] for fila in datos[:200]]
    figura, eje = plt.subplots(figsize=(11, 4.5))
    eje.plot(indices, valores, linewidth=0.8)
    eje.set(title="LCG: primeras 200 observaciones", xlabel="Observación n", ylabel="U(n)", ylim=(0, 1))
    figura.tight_layout()
    figura.savefig(destino / "secuencia_200.png", dpi=160)
    plt.close(figura)

    figura, eje = plt.subplots(figsize=(6.5, 6))
    valores = [fila[2] for fila in datos]
    eje.scatter(valores[:-1], valores[1:], s=2, alpha=0.45)
    eje.set(title="Pares consecutivos (10 000 valores)", xlabel="U(n)", ylabel="U(n+1)", xlim=(0, 1), ylim=(0, 1))
    figura.tight_layout()
    figura.savefig(destino / "pares_consecutivos.png", dpi=160)
    plt.close(figura)

    figura, eje = plt.subplots(figsize=(11, 4.5))
    eje.plot(indices[:100], [fila[2] for fila in datos[:100]], label=f"Semilla {semilla}", linewidth=1)
    eje.plot(indices[:100], [fila[2] for fila in datos_otra_semilla[:100]], label=f"Semilla {otra_semilla}", linewidth=1)
    eje.set(title="Comparación de semillas: primeras 100 observaciones", xlabel="Observación n", ylabel="U(n)", ylim=(0, 1))
    eje.legend()
    figura.tight_layout()
    figura.savefig(destino / "comparacion_semillas.png", dpi=160)
    plt.close(figura)
