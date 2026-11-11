"""Visualización; matplotlib es la única biblioteca de gráficas."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def graficar_frecuencias(resultado, ruta):
    etiquetas = [f'{i/10:.1f}–{(i+1)/10:.1f}' for i in range(10)]
    fig, eje = plt.subplots(figsize=(10, 5))
    eje.bar(etiquetas, resultado['observadas'], label='Frecuencia observada')
    eje.axhline(resultado['esperada'], color='red', linestyle='--', label='Frecuencia esperada')
    eje.set(title='Chi-cuadrado: frecuencias por intervalo', xlabel='Intervalo', ylabel='Frecuencia')
    eje.legend()
    eje.tick_params(axis='x', rotation=35)
    fig.tight_layout()
    fig.savefig(ruta, dpi=160)
    plt.close(fig)


def graficar_acumuladas(resultado, ruta):
    ordenados = resultado['ordenados']
    cantidad = len(ordenados)
    fig, eje = plt.subplots(figsize=(9, 5))
    eje.step([0] + ordenados + [1], [0] + [i / cantidad for i in range(1, cantidad + 1)] + [1],
             where='post', label='Fₙ(x) empírica')
    eje.plot([0, 1], [0, 1], '--', label='F(x)=x teórica')
    eje.set(title='Kolmogorov-Smirnov: distribuciones acumuladas', xlabel='Valor normalizado', ylabel='Probabilidad acumulada')
    eje.legend()
    fig.tight_layout()
    fig.savefig(ruta, dpi=160)
    plt.close(fig)
