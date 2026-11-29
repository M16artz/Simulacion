from pathlib import Path
from configuracion import CANTIDADES, CONSTANTES
from dominio.aceptacion_rechazo import aceptacion_rechazo
from infraestructura.generador import crear_generador
from presentacion.consola import mostrar_resultados
from presentacion.graficas import graficar_resultados


def ejecutar_practica() -> None:
    generador = crear_generador()
    destino = Path(__file__).resolve().parents[1]
    for constante in CONSTANTES:
        resultados = [aceptacion_rechazo(n, constante, generador) for n in CANTIDADES]
        mostrar_resultados(resultados)
        graficar_resultados(resultados, destino)
