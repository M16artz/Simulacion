"""Compara las dos implementaciones y produce la tabla y gráficas de la práctica."""

import csv
from pathlib import Path

RUTA_RESULTADOS = Path(__file__).resolve().parent.parent / "resultados"


def leer_resultados(nombre: str) -> dict[int, dict]:
    with (RUTA_RESULTADOS / nombre).open(newline="", encoding="utf-8") as archivo:
        return {int(fila["N"]): fila for fila in csv.DictReader(archivo)}


def comparar() -> None:
    python = leer_resultados("python.csv")
    java = leer_resultados("java.csv")
    if python.keys() != java.keys():
        raise ValueError("Los tamaños de muestra de ambos lenguajes no coinciden")

    filas = []
    for cantidad in sorted(python):
        p, j = python[cantidad], java[cantidad]
        if (p["puntos_dentro"] != j["puntos_dentro"] or
                p["pi_estimado"] != j["pi_estimado"]):
            raise ValueError(f"Las secuencias o los resultados no coinciden en N={cantidad}")
        filas.append({"N": cantidad, "pi_estimado": p["pi_estimado"],
                      "error_absoluto": p["error_absoluto"],
                      "tiempo_python": p["tiempo_segundos"],
                      "tiempo_java": j["tiempo_segundos"]})

    with (RUTA_RESULTADOS / "comparacion.csv").open("w", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=list(filas[0]))
        escritor.writeheader()
        escritor.writerows(filas)

    print("TABLA COMPARATIVA (tiempos en segundos)")
    print(f"{'N':>10} {'PI ESTIMADO':>14} {'ERROR':>14} {'PYTHON':>12} {'JAVA':>12}")
    for fila in filas:
        print(f"{fila['N']:>10} {float(fila['pi_estimado']):>14.9f} "
              f"{float(fila['error_absoluto']):>14.9f} "
              f"{float(fila['tiempo_python']):>12.6f} {float(fila['tiempo_java']):>12.6f}")
    print("Verificación: ambas implementaciones coinciden en todos los tamaños.")

    # Visualización solicitada en los criterios de evaluación; requiere matplotlib.
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("Para generar gráficas instala matplotlib: pip install matplotlib")
        return

    tamanos = [fila["N"] for fila in filas]
    errores = [float(fila["error_absoluto"]) for fila in filas]
    tiempos_python = [float(fila["tiempo_python"]) for fila in filas]
    tiempos_java = [float(fila["tiempo_java"]) for fila in filas]

    plt.figure()
    plt.plot(tamanos, errores, marker="o")
    plt.xscale("log")
    plt.xlabel("Cantidad de puntos (N)")
    plt.ylabel("Error absoluto")
    plt.title("Error de la estimación de π")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(RUTA_RESULTADOS / "error_por_muestra.png", dpi=150)
    plt.close()

    plt.figure()
    plt.plot(tamanos, tiempos_python, marker="o", label="Python")
    plt.plot(tamanos, tiempos_java, marker="o", label="Java")
    plt.xscale("log")
    plt.xlabel("Cantidad de puntos (N)")
    plt.ylabel("Tiempo (segundos)")
    plt.title("Tiempo de ejecución por lenguaje")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(RUTA_RESULTADOS / "tiempos_por_lenguaje.png", dpi=150)
    plt.close()
    print("Gráficas guardadas en la carpeta resultados/")


if __name__ == "__main__":
    comparar()
