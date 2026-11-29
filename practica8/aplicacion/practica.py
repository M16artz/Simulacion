import numpy as np

from configuracion import CANTIDAD_MUESTRA, TASA_INICIAL, TASAS_EXPERIMENTO
from dominio.distribuciones import transformada_inversa, densidad_exponencial
from dominio.estadisticas import calcular_media, calcular_varianza, comparar_estadisticas
from infraestructura.generador import generar_uniformes
from presentacion.consola import (mostrar_uniformes, mostrar_exponenciales,
                                  mostrar_comparacion, mostrar_tabla)
from presentacion.graficas import (graficar_uniformes, graficar_exponencial,
                                   graficar_comparacion)


def ejecutar_practica() -> None:
    #Generacion de variables uniformes.
    uniformes = generar_uniformes(CANTIDAD_MUESTRA)
    mostrar_uniformes(calcular_media(uniformes), calcular_varianza(uniformes))
    graficar_uniformes(uniformes)

    #Transformada inversa.
    exponenciales = transformada_inversa(uniformes, TASA_INICIAL)
    mostrar_exponenciales(exponenciales, TASA_INICIAL)

    #Comparacion con la densidad teorica.
    valores = np.linspace(0, exponenciales.max(), 500)
    densidad = densidad_exponencial(valores, TASA_INICIAL)
    graficar_exponencial(exponenciales, valores, densidad, TASA_INICIAL)

    #Comparar medidas estadisticas.
    mostrar_comparacion(comparar_estadisticas(exponenciales, TASA_INICIAL))

    #Experimentar con diferentes tasas.
    muestras = {}
    resultados = []
    for tasa in TASAS_EXPERIMENTO:
        muestra = transformada_inversa(uniformes, tasa)
        muestras[tasa] = muestra
        resultados.append(comparar_estadisticas(muestra, tasa))
    mostrar_tabla(resultados)
    graficar_comparacion(muestras)
