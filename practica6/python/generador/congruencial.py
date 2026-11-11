"""Generación congruencial lineal sin bibliotecas aleatorias."""

def generar(cantidad, semilla=12345, multiplicador=1664525,
            incremento=1013904223, modulo=2**32):
    if cantidad <= 0 or modulo <= 1 or not 0 <= semilla < modulo:
        raise ValueError('Cantidad, módulo o semilla no válidos')
    estado = semilla
    numeros = []
    for _ in range(cantidad):
        estado = (multiplicador * estado + incremento) % modulo
        numeros.append((estado, estado / modulo))
    return numeros
