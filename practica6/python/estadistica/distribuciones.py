"""Valores p calculados numéricamente, sin scipy ni pruebas preimplementadas."""
import math

TOLERANCIA = 1e-14
MAX_ITERACIONES = 10000


def gamma_superior_regularizada(a, x):
    """Q(a,x)=Gamma(a,x)/Gamma(a), mediante serie o fracción continua."""
    if a <= 0 or x < 0:
        raise ValueError('Parámetros inválidos para gamma')
    if x == 0:
        return 1.0
    factor = math.exp(-x + a * math.log(x) - math.lgamma(a))
    if x < a + 1:
        termino = 1.0 / a
        suma = termino
        for indice in range(1, MAX_ITERACIONES + 1):
            termino *= x / (a + indice)
            suma += termino
            if abs(termino) < abs(suma) * TOLERANCIA:
                return max(0.0, min(1.0, 1.0 - suma * factor))
    else:
        minimo = 1e-300
        b = x + 1 - a
        c = 1.0 / minimo
        d = 1.0 / (b if abs(b) > minimo else minimo)
        h = d
        for indice in range(1, MAX_ITERACIONES + 1):
            an = -indice * (indice - a)
            b += 2
            d = an * d + b
            if abs(d) < minimo:
                d = minimo
            c = b + an / c
            if abs(c) < minimo:
                c = minimo
            d = 1 / d
            cambio = d * c
            h *= cambio
            if abs(cambio - 1) < TOLERANCIA:
                return max(0.0, min(1.0, factor * h))
    raise ArithmeticError('No convergió el cálculo de gamma')


def valor_p_chi_cuadrado(estadistico, grados_libertad):
    return gamma_superior_regularizada(grados_libertad / 2, estadistico / 2)


def valor_p_ks(estadistico, cantidad):
    """Aproximación asintótica de Kolmogorov con corrección para n finito.

    p ≈ 2 Σ (-1)^(j-1) exp(-2 j² λ²),
    λ=(sqrt(n)+0.12+0.11/sqrt(n))*D.
    """
    if not 0 <= estadistico <= 1 or cantidad <= 0:
        raise ValueError('Estadístico KS o cantidad inválidos')
    if estadistico == 0:
        return 1.0
    raiz = math.sqrt(cantidad)
    escala = (raiz + 0.12 + 0.11 / raiz) * estadistico
    # Para escala pequeña, la forma complementaria evita cancelaciones.
    if escala < 1.18:
        suma = 0.0
        for indice in range(1, MAX_ITERACIONES + 1):
            termino = math.exp(-((2 * indice - 1)**2) * math.pi**2 /
                               (8 * escala**2))
            suma += termino
            if termino < TOLERANCIA:
                break
        p = 1 - math.sqrt(2 * math.pi) * suma / escala
    else:
        suma = 0.0
        for indice in range(1, MAX_ITERACIONES + 1):
            termino = 2 * (-1 if indice % 2 == 0 else 1) * math.exp(-2 * indice**2 * escala**2)
            suma += termino
            if abs(termino) < TOLERANCIA:
                break
        p = suma
    return max(0.0, min(1.0, p))
