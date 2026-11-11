# APE 5 — Generador Congruencial Lineal (Python + Java)

Práctica de Simulación, quinto ciclo de Computación, UNL. Se toma como base la guía de práctica N.º 05. Implementa **X(n+1) = (a X(n) + c) mod m** y **U(n)=X(n)/m**, con **a=1664525**, **c=1013904223**, **m=2^32** y **X0=12345**. Se generan 10 000 observaciones, comparan ambas implementaciones, visualizan resultados, comprueba el período y repite con otra semilla.

## Estructura (sin sobreingeniería)

```text
APE5_LCG/
├── python/
│   ├── principal.py                 # Orquesta la práctica y ejecuta Java
│   ├── generador/congruencial.py    # Algoritmo LCG y parámetros
│   ├── analisis/archivos.py         # CSV y tabla comparativa
│   ├── analisis/periodo.py          # Prueba matemática del período
│   ├── analisis/graficas.py         # Gráficas PNG
│   ├── pruebas/test_congruencial.py # Pruebas unitarias
│   └── requirements.txt
├── java/src/ape5/
│   ├── generador/GeneradorCongruencial.java
│   ├── analisis/ExportadorCsv.java
│   └── aplicacion/Principal.java
└── resultados/                     # Archivos generados
```

Las clases y funciones usan nombres en español; se mantienen las convenciones de cada lenguaje. No se añaden interfaces, patrones o dependencias innecesarias.

## Requisitos

- Python 3.10 o superior.
- JDK 17 o superior (`javac` y `java` disponibles en PATH).
- `matplotlib` solo para gráficas (los cálculos y CSV no requieren paquetes externos).

## Ejecución completa

Desde la carpeta `APE5_LCG`:

```bash
python -m pip install -r python/requirements.txt
python python/principal.py
```

En algunas distribuciones de Linux es necesario `python3` y `python3 -m pip`.

El comando **compila Java**, ejecuta ambas versiones con semilla 12345 y 10000 datos, **compara las 10 000 observaciones**, guarda la tabla de las primeras 20, repite con semilla 54321, verifica el período mediante Hull-Dobell y crea tres gráficas. Los archivos están en `resultados/`.

Ejecutar sin gráficas, si no se instaló matplotlib:

```bash
python python/principal.py --sin-graficas
```

Cambiar la semilla principal y número de observaciones (mínimo 20 en la práctica completa):

```bash
python python/principal.py --semilla 777 --cantidad 10000
```

Si se usa la semilla alternativa 54321 como principal, la otra semilla es 12345. Los nombres `python_10000.csv` y `java_10000.csv` se mantienen aunque se cambie `--cantidad`.

## Ejecutar Java de manera independiente

Linux/macOS (desde la carpeta raíz):

```bash
mkdir -p java/bin
javac -encoding UTF-8 -d java/bin java/src/ape5/generador/GeneradorCongruencial.java java/src/ape5/analisis/ExportadorCsv.java java/src/ape5/aplicacion/Principal.java
java -cp java/bin ape5.aplicacion.Principal 12345 10000 resultados/java_10000.csv
```

Windows PowerShell (desde la carpeta raíz):

```powershell
New-Item -ItemType Directory -Force java/bin | Out-Null
javac -encoding UTF-8 -d java/bin java/src/ape5/generador/GeneradorCongruencial.java java/src/ape5/analisis/ExportadorCsv.java java/src/ape5/aplicacion/Principal.java
java -cp java/bin ape5.aplicacion.Principal 12345 10000 resultados/java_10000.csv
```

## Ejecutar pruebas Python

Desde `APE5_LCG`:

```bash
cd python
python -m unittest discover -s pruebas -v
```

## Archivos de salida

| Archivo | Contenido |
| --- | --- |
| `python_10000.csv` | Secuencia Python con n, Xn y Un. |
| `java_10000.csv` | Secuencia Java con n, Xn y Un. |
| `comparacion_primeras_20.csv` | Tabla solicitada con las primeras 20 observaciones lado a lado. |
| `comparacion_10000.csv` | Comparación completa de las 10 000 observaciones. |
| `python_semilla_alternativa.csv` | Secuencia de Python con otra semilla. |
| `java_semilla_alternativa.csv` | Secuencia de Java con otra semilla. |
| `comparacion_semilla_alternativa.csv` | Verificación cruzada con otra semilla. |
| `secuencia_200.png` | Primeros 200 valores normalizados. |
| `pares_consecutivos.png` | Dispersión U(n) frente a U(n+1). |
| `comparacion_semillas.png` | Comparación gráfica de dos semillas. |
| `analisis.txt` | Prueba del período y resumen. |

**Convención de índice:** X0 es la semilla, y las 10 000 observaciones empiezan en X1. **Comparación:** se exige igualdad exacta de los enteros Xn e índices y tolerancia de 10^-11 en valores normalizados (se guardan 12 decimales). **Java usa `long`**, porque el módulo 2^32 y el producto sobrepasan el rango de `int`.

## Análisis del período

El **teorema de Hull-Dobell** establece que un LCG mixto tiene período completo m si: (1) `mcd(c,m)=1`; (2) cada factor primo de `m` divide `a-1`; (3) si `m` es múltiplo de 4, `a-1` también. Aquí: `c` es impar, el único factor primo de `2^32` es `2`, y `a-1=1 664 524` es divisible por 4. Se cumplen todas las condiciones. Por eso, el **período teórico es 2^32 = 4 294 967 296 estados**, para cualquier semilla válida. **No significa que hayamos recorrido 4 294 967 296 valores en el experimento**: aquí se generan 10 000 y se justifica el período matemáticamente.

## Conclusiones para la práctica

1. Con los mismos parámetros y semilla, Python y Java deben producir exactamente los mismos estados enteros: el LCG es determinista.
2. La normalización produce valores dentro de [0, 1), pero ser pseudoaleatorio no es equivalente a ser aleatorio verdadero.
3. Cambiar X0 modifica la secuencia observada; el período completo no cambia mientras se mantengan a, c y m.
4. Con parámetros inadecuados, el generador puede repetir estados prematuramente o presentar patrones no deseados.
5. Reproducir el resultado en dos lenguajes ayuda a identificar errores de implementación y manejo de tipos enteros.

## Preguntas de control

- **¿Qué significa pseudoaleatorio?** Una secuencia calculada de modo determinista que presenta algunas características parecidas a las de una secuencia aleatoria.
- **¿Qué función cumple la semilla?** Determina el estado inicial X0 y, por ello, la secuencia concreta generada.
- **¿Qué significa período?** Número de pasos antes de que vuelva a repetirse un estado y, por consiguiente, la secuencia.
- **¿Qué ocurre con parámetros inadecuados?** Puede reducirse el período y producir patrones o correlaciones fuertes.
- **¿Qué ventaja tiene implementarlo en dos lenguajes?** Permite verificar que el algoritmo y sus resultados son reproducibles e independientes del lenguaje.
