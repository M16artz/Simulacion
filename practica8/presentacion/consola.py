import numpy as np
import pandas as pd


def mostrar_uniformes(media: float, varianza: float) -> None:
    print("\n1. Generación de variables uniformes")
    print(f"Media: {media:.6f}")
    print(f"Varianza: {varianza:.6f}")


def mostrar_exponenciales(muestra: np.ndarray, tasa: float) -> None:
    print(f"\n2. Transformada inversa (λ = {tasa})")
    print("Primeros 10 valores:")
    for indice, valor in enumerate(muestra[:10], start=1):
        print(f"{indice:2}. {valor:.6f}")
    print(f"Cantidad generada: {muestra.size}")


def mostrar_comparacion(resultado: dict) -> None:
    print("\n4. Comparación de medidas estadísticas")
    for nombre, valor in resultado.items():
        print(f"{nombre}: {valor:.6f}")


def mostrar_tabla(resultados: list[dict]) -> None:
    print("\n5. Experimentación con diferentes tasas")
    columnas = ["λ", "Media teórica", "Media experimental",
                "Varianza teórica", "Varianza experimental"]
    tabla = pd.DataFrame(resultados)[columnas]
    print(tabla.to_string(index=False, float_format=lambda valor: f"{valor:.6f}"))
