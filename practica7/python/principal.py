"""Ejecuta los cuatro tamaños de muestra solicitados y guarda los resultados."""

import csv
from pathlib import Path

from simulacion import estimar_pi

MUESTRAS = (1_000, 10_000, 100_000, 1_000_000)
SALIDA = Path(__file__).resolve().parent.parent / "resultados" / "python.csv"


def main() -> None:
    resultados = [estimar_pi(cantidad) for cantidad in MUESTRAS]
    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    with SALIDA.open("w", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow(("N", "puntos_dentro", "pi_estimado", "error_absoluto", "tiempo_segundos"))
        for dato in resultados:
            escritor.writerow((dato.cantidad_puntos, dato.puntos_dentro,
                               f"{dato.pi_estimado:.12f}", f"{dato.error_absoluto:.12f}",
                               f"{dato.tiempo_segundos:.9f}"))

    print("PYTHON: ESTIMACIÓN DE PI POR MONTE CARLO")
    print(f"{'N':>10} {'PI ESTIMADO':>15} {'ERROR':>15} {'TIEMPO (s)':>14}")
    for dato in resultados:
        print(f"{dato.cantidad_puntos:>10} {dato.pi_estimado:>15.10f} "
              f"{dato.error_absoluto:>15.10f} {dato.tiempo_segundos:>14.6f}")
    print(f"Resultados guardados en: {SALIDA}")


if __name__ == "__main__":
    main()
