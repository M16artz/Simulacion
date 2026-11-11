"""Estadísticos definidos explícitamente en la guía APE 6."""
from .distribuciones import valor_p_chi_cuadrado, valor_p_ks


def decision(valor_p, alfa=0.05):
    return 'No se rechaza H0' if valor_p >= alfa else 'Se rechaza H0'


def chi_cuadrado(numeros, intervalos=10, alfa=0.05):
    if not numeros or intervalos < 2:
        raise ValueError('La muestra no puede estar vacía y k debe ser >= 2')
    frecuencias = [0] * intervalos
    for numero in numeros:
        if not 0 <= numero < 1:
            raise ValueError('Los números deben estar en [0,1)')
        posicion = min(int(numero * intervalos), intervalos - 1)
        frecuencias[posicion] += 1
    esperado = len(numeros) / intervalos
    contribuciones = [(observado - esperado)**2 / esperado for observado in frecuencias]
    estadistico = sum(contribuciones)
    grados_libertad = intervalos - 1
    valor_p = valor_p_chi_cuadrado(estadistico, grados_libertad)
    return {'observadas': frecuencias, 'esperada': esperado,
            'contribuciones': contribuciones, 'estadistico': estadistico,
            'grados_libertad': grados_libertad, 'valor_p': valor_p,
            'decision': decision(valor_p, alfa)}


def kolmogorov_smirnov(numeros, alfa=0.05):
    if not numeros or any(not 0 <= numero < 1 for numero in numeros):
        raise ValueError('La muestra debe contener valores de [0,1)')
    ordenados = sorted(numeros)
    cantidad = len(ordenados)
    diferencias_positivas = []
    diferencias_negativas = []
    for indice, numero in enumerate(ordenados, start=1):
        # F(x)=x; D+=max(i/n-x_i); D-=max(x_i-(i-1)/n).
        diferencias_positivas.append(indice / cantidad - numero)
        diferencias_negativas.append(numero - (indice - 1) / cantidad)
    d_positivo = max(diferencias_positivas)
    d_negativo = max(diferencias_negativas)
    estadistico = max(d_positivo, d_negativo)
    valor_p = valor_p_ks(estadistico, cantidad)
    return {'d_positivo': d_positivo, 'd_negativo': d_negativo,
            'estadistico': estadistico, 'valor_p': valor_p,
            'decision': decision(valor_p, alfa), 'ordenados': ordenados}
