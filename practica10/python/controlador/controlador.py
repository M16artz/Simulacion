# Controlador: hace los pasos de la guía en orden y le pasa los resultados a la vista.
# Se lee de arriba hacia abajo como las Actividades 1 a 4; los valores están en modelo/parametros.py.
import os

from modelo.simulador import Simulador
from vista import archivo_csv, graficas
from vista.consola import Consola

# La carpeta resultados/ está en la raíz del proyecto, tres niveles arriba de este archivo
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CARPETA_RESULTADOS = os.path.join(RAIZ, "resultados")


class Controlador:

    # Ejecuta toda la práctica, paso por paso
    def ejecutar(self):
        consola = Consola()

        try:
            resultado = Simulador().ejecutar()
        except Simulador.ErrorConfiguracion as error:
            for problema in str(error).splitlines():
                consola.mostrar_mensaje("Parámetro no válido -> " + problema)
            return

        muestras = resultado.muestras
        histogramas = resultado.histogramas
        filas = resultado.convergencia
        tamanos = resultado.tamanos_convergencia

        consola.mostrar_inicio(
            resultado.n, resultado.semilla, resultado.distribuciones, resultado.intervalos
        )
        consola.mostrar_medidas(muestras)
        consola.mostrar_aceptacion(muestras)
        consola.mostrar_convergencia(filas, tamanos, resultado.repeticiones)

        # Guardar los tres CSV de Python
        archivo_csv.guardar_medidas(os.path.join(CARPETA_RESULTADOS, "medidas_python.csv"), muestras)
        archivo_csv.guardar_histogramas(os.path.join(CARPETA_RESULTADOS, "histogramas_python.csv"),
                                        muestras, histogramas)
        archivo_csv.guardar_convergencia(os.path.join(CARPETA_RESULTADOS, "convergencia_python.csv"), filas)

        # Actividad 3: una gráfica por distribución, la de tasas de aceptación y la de convergencia
        for i in range(len(muestras)):
            graficas.grafica_distribucion(muestras[i], histogramas[i], graficas.COLORES[i])
        graficas.grafica_aceptacion(muestras)
        graficas.grafica_convergencia(filas, tamanos)
        consola.mostrar_mensaje("Gráficas guardadas en la carpeta graficas/.")
        graficas.mostrar()
