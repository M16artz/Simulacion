# Práctica 6 — Validación estadística de números pseudoaleatorios

Implementación en Python y Java de pruebas de uniformidad (**chi-cuadrado** y
**Kolmogorov-Smirnov**) sobre la secuencia generada por un LCG congruencial
lineal. No se usa SciPy, `random`, generadores automáticos ni librerías de
pruebas estadísticas.

## 1. Requisitos previos

- **Python 3**. El repositorio no declara una versión mínima ni una matriz de versiones probadas.
- JDK con `javac` y `java` disponibles en el `PATH`; el repositorio no declara una versión mínima ni versiones probadas.
- `matplotlib` para las gráficas (no hay archivo `requirements.txt` en esta
  práctica; se instala directamente).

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

Abre una terminal en la raíz del repositorio. Los comandos siguientes entran en `practica6` (la carpeta que contiene `python/`, `java/` y
`resultados/`):

**Linux / macOS:**

```bash
cd practica6
python3 -m venv .venv
source .venv/bin/activate
```

**Windows (PowerShell):**

```powershell
cd practica6
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Si no deseas activar el entorno o PowerShell bloquea el script de activación, usa su intérprete directamente (desde `practica6`):

```powershell
.\.venv\Scripts\python.exe -m pip install matplotlib
.\.venv\Scripts\python.exe python\principal.py --cantidad 10000 --semilla 12345
```

**Windows (CMD):**

```bat
cd practica6
py -3 -m venv .venv
.venv\Scripts\activate.bat
```

Si ya existe `venv/` de ejecuciones anteriores, actívalo
(`source venv/bin/activate` o `venv\Scripts\Activate.ps1`).

## 3. Instalar dependencias

Con el entorno activado, desde `practica6`:

```bash
python -m pip install --upgrade pip
python -m pip install matplotlib
```

Solo hace falta `matplotlib`; el resto del código usa la biblioteca estándar.

## 4. Ejecutar la práctica completa

Los comandos se ejecutan **desde la raíz de `practica6`**. Las rutas CSV de Java y una ruta relativa pasada a `--salida` se interpretan desde el directorio actual; las salidas con el mismo nombre se reemplazan.

### 4.1 Compilar y ejecutar Java

Los argumentos de Java son `cantidad semilla ruta_csv`.

**Linux / macOS:**

```bash
mkdir -p java/bin
javac -d java/bin $(find java/src -name '*.java')
java -cp java/bin ape6.aplicacion.Principal 10000 12345 resultados/secuencia_java.csv
```

**Windows (PowerShell):**

```powershell
New-Item -ItemType Directory -Force java/bin | Out-Null
$fuentes = Get-ChildItem java/src -Recurse -Filter *.java | ForEach-Object FullName
javac -d java/bin $fuentes
java -cp java/bin ape6.aplicacion.Principal 10000 12345 resultados/secuencia_java.csv
```

**Windows (CMD):**

```bat
mkdir java\bin
javac -d java\bin java\src\ape6\aplicacion\Principal.java java\src\ape6\datos\ExportadorCsv.java java\src\ape6\estadistica\Distribuciones.java java\src\ape6\estadistica\PruebasUniformidad.java java\src\ape6\generador\GeneradorCongruencial.java
java -cp java\bin ape6.aplicacion.Principal 10000 12345 resultados\secuencia_java.csv
```

### 4.2 Ejecutar Python y comparar

```bash
python python/principal.py --cantidad 10000 --semilla 12345 --java resultados/secuencia_java.csv
```

Opciones:

| Opción | Valor por defecto | Descripción |
| --- | --- | --- |
| `--cantidad` | `10000` | Tamaño de la muestra. |
| `--semilla` | `12345` | Semilla del LCG. |
| `--salida` | `resultados/` | Carpeta donde se escriben los archivos. |
| `--java` | (ninguno) | CSV de Java para comparar con Python. |

Sin `--java` se ejecuta solo el análisis Python. La ejecución imprime el
informe y genera en `resultados/`: `secuencia_python.csv`,
`frecuencias_chi.csv`, `frecuencias_chi.png`, `acumuladas_ks.png`,
`informe.txt` y, si se indicó `--java`, `comparacion_python_java.csv`.

### 4.3 Otras configuraciones

La guía pide comparar configuraciones: se incluyen semilla `54321` y tamaños
`1000`, `10000`, `100000` y `1000000` (los dos últimos, bajo demanda). Ejecuta
**ambos** programas con la misma semilla y guarda cada corrida en una carpeta
distinta para no sobrescribir resultados:

```bash
java -cp java/bin ape6.aplicacion.Principal 1000 54321 resultados/muestra_1000/secuencia_java.csv
python python/principal.py --cantidad 1000 --semilla 54321 --salida resultados/muestra_1000 --java resultados/muestra_1000/secuencia_java.csv
```

## 5. Ejecutar las pruebas

Desde la raíz de `practica6`:

```bash
python -m unittest discover -s python/pruebas -v
```

Las pruebas automatizadas cubren Python; no se documenta una suite automatizada para Java. El análisis y la generación CSV no requieren dependencias externas; `matplotlib` es necesario para las gráficas.


## 6. Salir del entorno

```bash
deactivate
```

## 7. Organización del código

- `python/generador/` y `java/src/ape6/generador/`: algoritmo congruencial
  lineal.
- `python/estadistica/` y `java/src/ape6/estadistica/`: cálculo explícito de
  chi-cuadrado, KS y valores p.
- `python/datos/` y `java/src/ape6/datos/`: exportación/lectura CSV.
- `python/visualizacion/`: gráficas de frecuencias y funciones acumuladas.
- `python/principal.py` y `java/src/ape6/aplicacion/`: ejecución.
- `python/pruebas/`: comprobaciones unitarias.

## 8. Fórmulas utilizadas

- `X(n+1) = (a X(n) + c) mod m`, `U(n) = X(n)/m`.
- Parámetros tomados de la Práctica 5: `a=1664525`, `c=1013904223`,
  `m=2^32`, semilla `12345`.
- `E_i = n/k`, `chi² = Σ (O_i-E_i)²/E_i`, `gl = k-1`, `k = 10`.
- `D+ = max_i(i/n - U_(i))`, `D- = max_i(U_(i)-(i-1)/n)`, `D = max(D+,D-)`.
- `p_chi = Q(gl/2, chi²/2)`: gamma superior regularizada por serie / fracción
  continua.
- `p_KS ≈ 2Σ(-1)^(j-1) exp(-2j²λ²)`, con
  `λ=(√n+0.12+0.11/√n)D` (aproximación asintótica con corrección finita, no
  valor p exacto). Para λ pequeña se evalúa la serie complementaria equivalente.
- H0: distribución uniforme `[0,1]`. Si `p >= 0.05` no se rechaza H0; si
  `p < 0.05` se rechaza H0.

## 9. Alcance y nota sobre la guía

La guía pide 10 000 valores y comparar otras configuraciones. Se incluyen
semilla 54321 y tamaños 1 000, 10 000, 100 000 y 1 000 000 (para los dos últimos
se ejecutan bajo demanda). La tabla de la página 6 contiene «π estimado» y
«Error», conceptos no definidos en ninguna actividad ni fórmula de esta
práctica: no se implementan ni se inventa un método de Monte Carlo ajeno al
procedimiento. Se presentan en cambio los estadísticos y valores p de las
pruebas que sí se solicitan.

## 10. Interpretación y preguntas de control

1. **Hipótesis nula:** proposición a contrastar; aquí, que las observaciones
   tienen distribución `U(0,1)`.
2. **Valor p:** probabilidad, bajo H0, de obtener un resultado al menos tan
   extremo como el observado.
3. **Rechazar H0:** evidencias estadísticas incompatibles con uniformidad al
   nivel `α` fijado.
4. **Chi-cuadrado frente a KS:** chi agrupa en diez intervalos y compara
   frecuencias; KS mide la distancia máxima entre funciones de distribución
   acumulada.
5. **Por qué no demuestra aleatoriedad verdadera:** superar estas pruebas no
   garantiza independencia, impredecibilidad ni aleatoriedad; el LCG es
   determinista.

## 11. Solución de problemas

- **`javac: command not found`**: instala JDK 17+ y configura el `PATH`.
- **`ModuleNotFoundError: No module named 'matplotlib'`**: repite el paso 3 con
  el entorno activado.
- **Las gráficas no se ven**: se guardan como PNG en la carpeta indicada por
  `--salida`; ábrelas con un visor de imágenes.

[Volver a la guía general del repositorio](../README.md).
