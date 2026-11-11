"""Lectura y escritura de archivos CSV."""
import csv
from pathlib import Path


def guardar_secuencia(ruta, secuencia):
    Path(ruta).parent.mkdir(parents=True, exist_ok=True)
    with open(ruta, 'w', newline='', encoding='utf-8') as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow(['numero', 'estado', 'normalizado'])
        for indice, (estado, normalizado) in enumerate(secuencia, start=1):
            escritor.writerow([indice, estado, format(normalizado, '.17g')])


def leer_secuencia(ruta):
    with open(ruta, newline='', encoding='utf-8') as archivo:
        return [(int(fila['estado']), float(fila['normalizado']))
                for fila in csv.DictReader(archivo)]


def guardar_tabla(ruta, encabezados, filas):
    with open(ruta, 'w', newline='', encoding='utf-8') as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow(encabezados)
        escritor.writerows(filas)
