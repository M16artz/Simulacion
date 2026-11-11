"""Lectura y escritura de los archivos CSV."""
import csv
from pathlib import Path


def guardar_secuencia(ruta: Path, datos: list[tuple[int, int, float]]) -> None:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    with ruta.open("w", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow(["indice", "estado", "normalizado"])
        for indice, estado, normalizado in datos:
            escritor.writerow([indice, estado, f"{normalizado:.12f}"])


def leer_secuencia(ruta: Path) -> list[tuple[int, int, float]]:
    with ruta.open(newline="", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)
        return [(int(fila["indice"]), int(fila["estado"]), float(fila["normalizado"]))
                for fila in lector]


def guardar_comparacion(ruta: Path, python: list, java: list, limite: int | None = None) -> int:
    if len(python) != len(java):
        raise ValueError("Los archivos tienen cantidades de observaciones distintas.")
    ruta.parent.mkdir(parents=True, exist_ok=True)
    diferencias = 0
    with ruta.open("w", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow(["indice", "estado_python", "estado_java", "u_python", "u_java", "coinciden"])
        for fila_python, fila_java in zip(python[:limite], java[:limite]):
            indice_p, estado_p, valor_p = fila_python
            indice_j, estado_j, valor_j = fila_java
            coincide = indice_p == indice_j and estado_p == estado_j and abs(valor_p - valor_j) < 1e-11
            diferencias += not coincide
            escritor.writerow([indice_p, estado_p, estado_j, f"{valor_p:.12f}",
                               f"{valor_j:.12f}", "SI" if coincide else "NO"])
    return diferencias
