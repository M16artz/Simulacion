"""Verificación matemática del período completo (Hull-Dobell)."""
from math import gcd
from generador.congruencial import MULTIPLICADOR, INCREMENTO, MODULO


def factores_primos(numero: int) -> set[int]:
    factores = set()
    divisor = 2
    while divisor * divisor <= numero:
        if numero % divisor == 0:
            factores.add(divisor)
            while numero % divisor == 0:
                numero //= divisor
        divisor += 1 if divisor == 2 else 2
    if numero > 1:
        factores.add(numero)
    return factores


def analizar_periodo() -> str:
    """Comprueba las condiciones necesarias y suficientes del período completo."""
    condicion_1 = gcd(INCREMENTO, MODULO) == 1
    condicion_2 = all((MULTIPLICADOR - 1) % p == 0 for p in factores_primos(MODULO))
    condicion_3 = MODULO % 4 != 0 or (MULTIPLICADOR - 1) % 4 == 0
    completo = condicion_1 and condicion_2 and condicion_3
    return ("ANALISIS DEL PERIODO (teorema de Hull-Dobell)\n"
            f"1. mcd(c, m) = 1: {condicion_1}\n"
            f"2. a-1 divisible por cada factor primo de m: {condicion_2}\n"
            f"3. Si m es multiplo de 4, a-1 es multiplo de 4: {condicion_3}\n"
            f"Periodo teorico: {MODULO:,} observaciones ({'completo' if completo else 'no garantizado'}).\n"
            "No se recorren 2^32 estados: se demuestra el periodo matematicamente.\n")
