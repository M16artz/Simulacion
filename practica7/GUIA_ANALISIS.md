# APE 7 — Análisis de resultados y preguntas de control

Resultados de ejemplo **ejecutados en este entorno** con semilla 12345. Los tiempos deben medirse otra vez en el computador donde se presente la práctica.

| N | π estimado | Error absoluto | Tiempo Python (s) | Tiempo Java (s) |
|---:|---:|---:|---:|---:|
| 1 000 | 3.172000 | 0.030407 | 0.000357 | 0.000113 |
| 10 000 | 3.158800 | 0.017207 | 0.003433 | 0.000676 |
| 100 000 | 3.141080 | 0.000513 | 0.037678 | 0.005553 |
| 1 000 000 | 3.142656 | 0.001063 | 0.393932 | 0.006360 |

## Análisis solicitado en la sección 6

**1. ¿Cómo cambia la estimación de π cuando aumenta N?** En estas ejecuciones pasa de 3.172000 a 3.158800, 3.141080 y 3.142656. Tiende a acercarse a π, pero no de forma monótona.

**2. ¿Qué relación existe entre N y el error absoluto?** En promedio, a mayor N, menor error esperado; para Monte Carlo la escala típica es proporcional a 1/√N. En una secuencia particular puede haber fluctuaciones.

**3. ¿Qué muestra obtuvo la mejor aproximación?** 100 000 puntos: error aproximado 0.000513, menor que el error de 1 000 000 puntos.

**4. ¿Qué lenguaje tuvo menor tiempo?** En esta ejecución Java fue más rápido en los cuatro tamaños; la medición depende del equipo, el ambiente de ejecución y el calentamiento de la JVM.

**5. ¿Por qué pueden ser diferentes los resultados?** Pueden variar si los programas usan distintos algoritmos de generación, semillas, formas de convertir valores a decimales o reglas geométricas. Con los mismos parámetros y el mismo orden de operaciones de esta implementación, el conteo y la estimación sí coinciden.

**6. ¿Qué importancia tienen los números pseudoaleatorios?** Constituyen los puntos del experimento y determinan qué proporción cae dentro del cuarto de círculo; una secuencia poco representativa puede sesgar la estimación.

**7. ¿Más puntos garantiza mejor resultado cada vez?** No. Aunque mejora la precisión esperada, no garantiza que el error absoluto disminuya en cada corrida. El caso de 100 000 frente a 1 000 000 puntos lo ilustra.

**8. ¿Aplicaciones reales?** Ingeniería: análisis de tolerancias y confiabilidad; economía: estimación de riesgo; informática: pruebas de algoritmos y simulación de redes; ciencias: integración numérica y modelos de fenómenos físicos.

## Preguntas de control de la sección 7

**1. ¿Qué es Monte Carlo?** Es una familia de métodos que aproximan cantidades mediante muestreo aleatorio o pseudoaleatorio y análisis estadístico.

**2. ¿Por qué el error disminuye al aumentar las muestras?** La proporción de puntos dentro del círculo suele estabilizarse al aumentar N, por la ley de los grandes números, aunque el error real fluctúa.

**3. ¿Precisión frente a costo?** Más muestras requieren más iteraciones y tiempo. Para reducir aproximadamente a la mitad el error típico se necesitan unas cuatro veces más muestras.

**4. ¿Diferencias entre Python y Java?** En estos resultados dieron los mismos valores numéricos, pero Java tardó menos en el cálculo medido.

**5. ¿Dónde más se usa Monte Carlo?** Evaluación de riesgos, inventarios, pronósticos, confiabilidad, integración y propagación de incertidumbre.

## Conclusiones orientativas

1. Ambos programas implementaron la misma estimación geométrica y generaron el mismo conteo de puntos para cada N al utilizar idéntica secuencia pseudoaleatoria.
2. El error absoluto fue menor con 100 000 puntos que con 1 000 000, por lo que aumentar el número de puntos no garantiza una mejora en cada ejecución.
3. El costo temporal aumentó con el tamaño de muestra y, en las condiciones de esta prueba, Java tuvo menor tiempo de ejecución.

## Evidencias recomendadas para la entrega

Capturas de la ejecución de `python/principal.py`, `java Principal`, `python/comparar.py`, de las gráficas generadas y de la tabla `resultados/comparacion.csv`. Adjuntar el video de demostración solicitado por la rúbrica si el docente lo requiere.
