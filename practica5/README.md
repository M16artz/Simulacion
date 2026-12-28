# Práctica 5 — Generador congruencial lineal (Python + Java)

Implementación de **X(n+1) = (a·X(n) + c) mod m** y **U(n) = X(n)/m**, con
`a=1664525`, `c=1013904223`, `m=2^32` y `X0=12345`. Se generan 10 000
observaciones, se comparan ambas implementaciones, se visualizan los resultados,
se comprueba el período y se repite con otra semilla.

[Índice de todas las prácticas](../README.md)

## 1. Requisitos previos

- **Python 3**; este proyecto no declara una versión mínima exacta.
- Un JDK con `javac` y `java` disponibles en el `PATH` (el
  script Python compila y ejecuta Java automáticamente).
- `matplotlib` solo para las gráficas; los cálculos y CSV no requieren paquetes
  externos.

Comprueba las herramientas:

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

Desde la raíz del repositorio, entra a `practica5` (la que contiene `python/`,
`java/` y `resultados/`):

**Linux / macOS:**

```bash
cd practica5
python3 -m venv .venv
source .venv/bin/activate
```

**Windows (PowerShell):**

```powershell
cd practica5
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Windows (CMD):**

```bat
cd practica5
py -3 -m venv .venv
.venv\Scripts\activate.bat
```

Si ya existe `venv/` de ejecuciones anteriores, actívalo
(`source venv/bin/activate` o `venv\Scripts\Activate.ps1`) en lugar de crear
`.venv`. Si PowerShell bloquea la activación, usa
`Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` solo en la sesión
actual o invoca el intérprete `.venv` sin activar.

## 3. Instalar dependencias

Con el entorno activado, desde `practica5`:

```bash
python -m pip install --upgrade pip
python -m pip install -r python/requirements.txt
```

La dependencia externa de Python es Matplotlib. Java se compila con `javac`
cuando se ejecuta el programa completo; no se instala desde `pip`.

## 4. Ejecutar la práctica completa

Desde **la raíz de `practica5`**, con el entorno activado:

```bash
python python/principal.py
```

El script compila Java, ejecuta ambas versiones con semilla `12345` y 10 000
datos, compara las 10 000 observaciones, guarda la tabla de las primeras 20,
repite con la semilla `54321`, verifica el período mediante Hull-Dobell y crea
tres gráficas. Todo queda en `resultados/`.
El programa vuelve a escribir los nombres de salida existentes; guarda una
copia si necesitas conservar una ejecución anterior. `--resultados` cambia la
carpeta común de salidas, pero los CSV mantienen el sufijo `10000` aunque
`--cantidad` tenga otro valor.

Opciones:

```bash
# Sin gráficas (si no se instaló matplotlib)
python python/principal.py --sin-graficas

# Cambiar semilla y cantidad (mínimo 20)
python python/principal.py --semilla 777 --cantidad 10000

# Cambiar la carpeta de salida
python python/principal.py --resultados resultados
```

Si se usa `54321` como semilla principal, la alternativa es `12345`. Los nombres
`python_10000.csv` y `java_10000.csv` se conservan aunque cambies `--cantidad`.

## 5. Ejecutar Java de manera independiente

Los argumentos son `semilla cantidad ruta_csv`. Desde la raíz de `practica5`:

**Linux / macOS:**

```bash
mkdir -p java/bin
javac -encoding UTF-8 -d java/bin \
  java/src/ape5/generador/GeneradorCongruencial.java \
  java/src/ape5/analisis/ExportadorCsv.java \
  java/src/ape5/aplicacion/Principal.java
java -cp java/bin ape5.aplicacion.Principal 12345 10000 resultados/java_10000.csv
```

**Windows (PowerShell):**

```powershell
New-Item -ItemType Directory -Force java/bin | Out-Null
javac -encoding UTF-8 -d java/bin java/src/ape5/generador/GeneradorCongruencial.java java/src/ape5/analisis/ExportadorCsv.java java/src/ape5/aplicacion/Principal.java
java -cp java/bin ape5.aplicacion.Principal 12345 10000 resultados/java_10000.csv
```

**Windows (CMD):**

```bat
mkdir java\bin
javac -encoding UTF-8 -d java\bin java\src\ape5\generador\GeneradorCongruencial.java java\src\ape5\analisis\ExportadorCsv.java java\src\ape5\aplicacion\Principal.java
java -cp java\bin ape5.aplicacion.Principal 12345 10000 resultados\java_10000.csv
```

## 6. Ejecutar las pruebas Python

Desde `practica5/python` (los tests importan los módulos de esa carpeta):

```bash
cd python
python -m unittest discover -s pruebas -v
```

## 7. Salir del entorno

```bash
deactivate
```

## 8. Estructura del proyecto

```text
practica5/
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
└── resultados/                      # Archivos generados
```

Las clases y funciones usan nombres en español y las convenciones de cada
lenguaje. No se añaden interfaces, patrones ni dependencias innecesarias.

## 9. Archivos de salida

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

**Convención de índice:** X0 es la semilla y las 10 000 observaciones empiezan
en X1. **Comparación:** se exige igualdad exacta de los enteros Xn y los índices,
y tolerancia de `10^-11` en los valores normalizados (se guardan 12 decimales).
Java usa `long`, porque el módulo `2^32` y el producto sobrepasan el rango de
`int`.

## 10. Análisis del período

El **teorema de Hull-Dobell** establece que un LCG mixto tiene período completo
`m` si: (1) `mcd(c,m)=1`; (2) cada factor primo de `m` divide `a-1`; (3) si `m`
es múltiplo de 4, `a-1` también. Aquí: `c` es impar, el único factor primo de
`2^32` es `2` y `a-1=1 664 524` es divisible por 4. Se cumplen todas las
condiciones, por lo que el **período teórico es
2^32 = 4 294 967 296 estados** para cualquier semilla válida. No significa que
el experimento recorra esos 4 294 967 296 valores: aquí se generan 10 000 y el
período se justifica matemáticamente.

## 11. Conclusiones para la práctica

1. Con los mismos parámetros y semilla, Python y Java producen exactamente los
   mismos estados enteros: el LCG es determinista.
2. La normalización produce valores en `[0, 1)`, pero ser pseudoaleatorio no es
   equivalente a ser aleatorio verdadero.
3. Cambiar X0 modifica la secuencia observada; el período completo no cambia
   mientras se mantengan `a`, `c` y `m`.
4. Con parámetros inadecuados, el generador puede repetir estados prematuramente
   o presentar patrones no deseados.
5. Reproducir el resultado en dos lenguajes ayuda a identificar errores de
   implementación y de manejo de tipos enteros.

## 12. Preguntas de control

- **¿Qué significa pseudoaleatorio?** Una secuencia calculada de modo
  determinista que presenta algunas características parecidas a las de una
  secuencia aleatoria.
- **¿Qué función cumple la semilla?** Determina el estado inicial X0 y, por
  ello, la secuencia concreta generada.
- **¿Qué significa período?** Número de pasos antes de que vuelva a repetirse un
  estado y, por consiguiente, la secuencia.
- **¿Qué ocurre con parámetros inadecuados?** Puede reducirse el período y
  producir patrones o correlaciones fuertes.
- **¿Qué ventaja tiene implementarlo en dos lenguajes?** Permite verificar que
  el algoritmo y sus resultados son reproducibles e independientes del lenguaje.

## 13. Solución de problemas

- **`javac: command not found`**: instala un JDK 17 o superior y agrégalo al
  `PATH`; la práctica completa necesita compilar Java.
- **`ModuleNotFoundError: No module named 'matplotlib'`**: instala
  `python/requirements.txt` o usa `--sin-graficas`.
- **Las gráficas no aparecen**: en entornos sin escritorio usa `--sin-graficas`;
  los CSV y `analisis.txt` se generan igual.
