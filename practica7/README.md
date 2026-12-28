# Práctica 7 — Estimación de π mediante Monte Carlo

Estimación de `π` con `N` pares `(x, y)` pseudoaleatorios en `[0, 1)`: se
comprueba si `x² + y² <= 1` y se usa `π ≈ 4·Nc/N`. Se calculan el error absoluto
y el tiempo de ejecución para `N = 1000, 10000, 100000, 1000000` en Python y
Java, y se comparan ambos resultados.

## 1. Requisitos previos

- **Python 3**. El repositorio no declara una versión mínima ni una matriz de versiones probadas.
- JDK con `javac` y `java` disponibles en el `PATH`; el repositorio no declara una versión mínima ni versiones probadas.
- `matplotlib` **opcional**, solo para las dos gráficas de la comparación (no
  hay `requirements.txt` en esta práctica).

```bash
# Linux / macOS
python3 --version
javac -version
java -version

# Windows (PowerShell o CMD): si no existe "python", usa "py -3"
python --version
py -3 --version
javac -version
java -version
```

## 2. Crear y activar el entorno virtual

Abre una terminal en la raíz del repositorio. Los comandos siguientes entran en `practica7` (la carpeta que contiene `python/`, `java/` y
`resultados/`):

**Linux / macOS:**

```bash
cd practica7
python3 -m venv .venv
source .venv/bin/activate
```

**Windows (PowerShell):**

```powershell
cd practica7
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Si no deseas activar el entorno o PowerShell bloquea el script de activación, usa su intérprete directamente (desde `practica7`):

```powershell
.\.venv\Scripts\python.exe -m pip install matplotlib
.\.venv\Scripts\python.exe python\principal.py
```

**Windows (CMD):**

```bat
cd practica7
py -3 -m venv .venv
.venv\Scripts\activate.bat
```

## 3. Instalar dependencias

No hay dependencias obligatorias. Si quieres las gráficas de la comparación:

```bash
python -m pip install --upgrade pip
python -m pip install matplotlib
```

El cálculo usa directamente las fórmulas: no se requieren NumPy ni Pandas, ni
bibliotecas que automaticen Monte Carlo.

## 4. Ejecutar la práctica completa

Todos los comandos se ejecutan **desde la raíz de `practica7`** y con el entorno
activado.

**Linux / macOS:**

```bash
python python/principal.py
javac -d java/bin java/src/*.java
java -cp java/bin Principal
python python/comparar.py
```

**Windows (PowerShell):**

```powershell
python python\principal.py
New-Item -ItemType Directory -Force java/bin | Out-Null
$fuentes = Get-ChildItem java/src -Filter *.java | ForEach-Object FullName
javac -d java/bin $fuentes
java -cp java/bin Principal
python python\comparar.py
```

**Windows (CMD):**

```bat
python python\principal.py
mkdir java\bin
javac -d java\bin java\src\*.java
java -cp java\bin Principal
python python\comparar.py
```

Si `python` no se reconoce en Windows, usa `py` (por ejemplo,
`py python\principal.py`).

### Qué hace cada comando

1. `python/principal.py` genera los cuatro tamaños de muestra en Python y
   escribe `resultados/python.csv`.
2. `javac ...` compila las cuatro clases Java en `java/bin/`.
3. `java -cp java/bin Principal` ejecuta la simulación Java y escribe
   `resultados/java.csv`.
4. `python/comparar.py` verifica que ambos CSV coincidan, genera
   `resultados/comparacion.csv` y, si matplotlib está instalado, las gráficas.

## 5. Salidas

- `resultados/python.csv`
- `resultados/java.csv`
- `resultados/comparacion.csv`: N, π estimado, error absoluto, tiempo Python y
  tiempo Java.
- `resultados/error_por_muestra.png`
- `resultados/tiempos_por_lenguaje.png`

Cada ejecución sobrescribe estos archivos.

## 6. Salir del entorno

```bash
deactivate
```

## 7. Estructura y parámetros

- `python/generador.py`: generador pseudoaleatorio LCG.
- `python/simulacion.py`: modelo Monte Carlo y cálculo de medidas.
- `python/principal.py`: ejecuta las cuatro muestras y exporta CSV.
- `java/src/GeneradorCongruencial.java`: generador LCG.
- `java/src/SimulacionMonteCarlo.java`: modelo Monte Carlo.
- `java/src/Resultado.java`: datos de resultado.
- `java/src/Principal.java`: ejecuta y exporta CSV.
- `python/comparar.py`: comprueba resultados, genera tabla y gráficas.

La guía no fija valores para el generador: se reutilizan los de la Práctica 6,
`a=1664525`, `c=1013904223`, `m=2^32`, semilla `12345`. Para **cada** tamaño de
muestra se reinicia la semilla en ambos programas, por lo que sus puntos y
estimaciones deben coincidir. Los tiempos sí pueden variar: son medidas
individuales, no promedios.

## 8. Interpretación

El error absoluto no necesariamente desciende en cada tamaño individual,
aunque suele reducirse al crecer N. El error típico de Monte Carlo desciende
aproximadamente con el orden `1/√N`. El costo computacional aumenta
aproximadamente con N. Los tiempos dependen del equipo, la carga del sistema,
el intérprete y la JVM; no son comparables universalmente.

## 9. Entregables pendientes del estudiante

La guía también solicita análisis de las ocho preguntas de resultados,
preguntas de control, conclusiones, evidencias y video de demostración. El
archivo `GUIA_ANALISIS.md` incluye los resultados observados y respuestas
orientativas a partir de la ejecución local; los tiempos definitivos para el
informe se deben medir en el equipo del estudiante.

> **Nota sobre la guía:** la rúbrica menciona M/M/1, pero todo el procedimiento
> y los objetivos corresponden a la estimación de π por Monte Carlo. No se
> implementó M/M/1.

## 10. Solución de problemas

- **`javac`/`java` no reconocidos**: instala JDK 17+ y agrégalo al `PATH`.
- **`comparar.py` dice que los resultados no coinciden**: ejecuta primero los
  dos programas con la misma semilla y comprueba que ambos CSV existan.
- **No se generan las PNG**: instala matplotlib y vuelve a ejecutar
  `python python/comparar.py`; la tabla CSV se genera igual sin esa dependencia.

## 11. Pruebas, salidas y guía general

No hay una suite de pruebas automatizadas. `python/comparar.py` comprueba que los resultados de Python y Java coincidan en los tamaños de muestra; los tiempos no se esperan iguales. Ejecuta primero ambos programas y después el comparador.

Los CSV y PNG se escriben en `practica7/resultados/`, calculado desde la ubicación de los scripts, y cada corrida reemplaza esos archivos. Si falta matplotlib, el comparador conserva la tabla CSV y explica que omitió las gráficas.

[Volver a la guía general del repositorio](../README.md).
