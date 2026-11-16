# APE 7 — Estimación de π mediante Monte Carlo

## Alcance
Se estima π mediante N pares `(x, y)` pseudoaleatorios en `[0, 1)`, comprobando si `x²+y² <= 1`, y utilizando `π ≈ 4·Nc/N`. Se calculan el error absoluto y el tiempo de ejecución para N = 1000, 10000, 100000 y 1000000 en Python y Java.

La guía no fija valores para el generador: se reutilizan los del APE anterior, `a=1664525`, `c=1013904223`, `m=2³²`, semilla `12345`. Para **cada** tamaño de muestra se reinicia la semilla en ambos programas, por lo que sus puntos y estimaciones deben coincidir. Los tiempos sí pueden variar, y son medidas individuales, no promedios.

## Estructura
- `python/generador.py`: generador pseudoaleatorio LCG.
- `python/simulacion.py`: modelo Monte Carlo y cálculo de medidas.
- `python/principal.py`: ejecuta las cuatro muestras y exporta CSV.
- `java/src/GeneradorCongruencial.java`: generador LCG.
- `java/src/SimulacionMonteCarlo.java`: modelo Monte Carlo.
- `java/src/Resultado.java`: datos de resultado.
- `java/src/Principal.java`: ejecuta y exporta CSV.
- `python/comparar.py`: comprueba resultados iguales, genera tabla y, si existe matplotlib, dos gráficas.
- `resultados/`: CSV y gráficas de la ejecución.

## Ejecutar
Desde la **raíz** `APE7_MonteCarlo`:

```bash
python python/principal.py
javac -d java/bin java/src/*.java
java -cp java/bin Principal
python python/comparar.py
```

En Windows, si `python` no está reconocido, usar `py`.

**Opcional para las gráficas**:
```bash
python -m pip install matplotlib
```

No se requieren NumPy ni Pandas para el cálculo: la guía los incluye como herramientas, pero las fórmulas se implementan directamente. No se usan bibliotecas que automaticen Monte Carlo.

## Salidas
- `resultados/python.csv`
- `resultados/java.csv`
- `resultados/comparacion.csv`: N, π estimado, error absoluto, tiempo Python, tiempo Java.
- `resultados/error_por_muestra.png`
- `resultados/tiempos_por_lenguaje.png`

## Interpretación
El error absoluto no necesariamente desciende en cada tamaño individual, aunque suele reducirse al crecer N. El error típico de Monte Carlo desciende aproximadamente con el orden `1/√N`. El costo computacional aumenta aproximadamente con N. Los tiempos dependen de equipo, carga del sistema, intérprete y JVM; no son comparables universalmente.

## Entregables pendientes del estudiante
La guía también solicita análisis de las ocho preguntas de resultados, preguntas de control, conclusiones, evidencias y video de demostración. El archivo `GUIA_ANALISIS.md` incluye los resultados observados y respuestas orientativas a partir de la ejecución local; los tiempos definitivos para el informe se deben medir en el equipo del estudiante.

**Nota sobre la guía:** la rúbrica menciona M/M/1, pero todo el procedimiento y los objetivos corresponden a la estimación de π por Monte Carlo. No se implementó M/M/1.
