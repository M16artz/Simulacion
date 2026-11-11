"""Punto de entrada: organiza los módulos sin contener cálculos estadísticos."""
import argparse
from pathlib import Path
from generador.congruencial import generar
from estadistica.pruebas import chi_cuadrado, kolmogorov_smirnov
from datos.archivos import guardar_secuencia, guardar_tabla, leer_secuencia
from visualizacion.graficas import graficar_frecuencias, graficar_acumuladas


def ejecutar(cantidad, semilla, salida, ruta_java=None):
    salida.mkdir(parents=True, exist_ok=True)
    secuencia = generar(cantidad, semilla)
    guardar_secuencia(salida / 'secuencia_python.csv', secuencia)
    normalizados = [valor for _, valor in secuencia]
    chi = chi_cuadrado(normalizados)
    ks = kolmogorov_smirnov(normalizados)
    guardar_tabla(salida / 'frecuencias_chi.csv',
                  ['intervalo', 'observada', 'esperada', 'contribucion_chi'],
                  [(f'[{i/10:.1f}, {(i+1)/10:.1f}{")" if i < 9 else ")"}',
                    chi['observadas'][i], chi['esperada'], chi['contribuciones'][i])
                   for i in range(10)])
    graficar_frecuencias(chi, salida / 'frecuencias_chi.png')
    graficar_acumuladas(ks, salida / 'acumuladas_ks.png')
    informe = (f'Muestra: {cantidad}; semilla: {semilla}; alfa: 0.05\n'
               f'Chi-cuadrado: estadístico={chi["estadistico"]:.10f}; gl={chi["grados_libertad"]}; '
               f'p={chi["valor_p"]:.10g}; {chi["decision"]}\n'
               f'KS: D+={ks["d_positivo"]:.10f}; D-={ks["d_negativo"]:.10f}; '
               f'D={ks["estadistico"]:.10f}; p aproximado={ks["valor_p"]:.10g}; {ks["decision"]}\n')
    if ruta_java:
        valores_java = leer_secuencia(ruta_java)
        if len(valores_java) != cantidad:
            raise ValueError('Python y Java generaron cantidades distintas')
        guardar_tabla(salida / 'comparacion_python_java.csv',
                      ['n', 'estado_python', 'estado_java', 'u_python', 'u_java', 'coinciden'],
                      [(i, p[0], j[0], format(p[1], '.17g'), format(j[1], '.17g'), p == j)
                       for i, (p, j) in enumerate(zip(secuencia, valores_java), 1)])
        coincidencias = sum(p == j for p, j in zip(secuencia, valores_java))
        informe += f'Coincidencias Python-Java: {coincidencias}/{cantidad}\n'
    (salida / 'informe.txt').write_text(informe, encoding='utf-8')
    print(informe)


if __name__ == '__main__':
    analizador = argparse.ArgumentParser(description='APE 6: uniformidad de LCG')
    analizador.add_argument('--cantidad', type=int, default=10000)
    analizador.add_argument('--semilla', type=int, default=12345)
    analizador.add_argument('--salida', type=Path, default=Path(__file__).resolve().parent.parent / 'resultados')
    analizador.add_argument('--java', type=Path, help='CSV generado por Java para comparar')
    opciones = analizador.parse_args()
    ejecutar(opciones.cantidad, opciones.semilla, opciones.salida, opciones.java)
