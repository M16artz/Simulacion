# Práctica 10 - Análisis y generación de distribuciones de probabilidad

Esta práctica implementa en Python un generador congruencial lineal y nueve distribuciones. Para cada una calcula medidas muestrales, compara con valores teóricos y genera histogramas; además estudia la convergencia del error según el tamaño de muestra.

## Inicio rápido

Se necesita Python 3, `pip` y el componente `venv`. El repositorio no declara una versión mínima ni una matriz de versiones probadas. La dependencia Python declarada es `matplotlib` (`requirements.txt`). No se necesita Java. Los comandos parten de la raíz del repositorio y cambian a `practica10`.

### Linux (Bash)

```bash
cd practica10
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python python/main.py
```

### Windows (PowerShell)

```powershell
Set-Location practica10
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python python\main.py
```

La activación es opcional. Para instalar y ejecutar usando directamente el intérprete del entorno:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe python\main.py
```

Para salir del entorno activo, ejecuta `deactivate`.

## Qué hace la ejecución

`python/main.py` ejecuta el controlador: valida la configuración, muestra resultados en consola, escribe tres CSV, guarda once PNG en `graficas/` y abre las gráficas con Matplotlib. Cierra las ventanas para que el programa termine. Requiere un entorno gráfico para mostrar las ventanas.

| Ubicación | Contenido |
| --- | --- |
| `resultados/medidas_python.csv` | tamaño, intentos, aceptaciones y medidas por distribución |
| `resultados/histogramas_python.csv` | límites y frecuencias por intervalo |
| `resultados/convergencia_python.csv` | errores de media y varianza por tamaño de muestra |
| `graficas/distribucion_<nombre>.png` (9) | histogramas y densidad o masa teórica |
| `graficas/tasas_aceptacion.png` | aceptación experimental y referencia teórica |
| `graficas/convergencia_tamano.png` | error frente al tamaño de muestra |

Las rutas de salida parten de la ubicación del código, no del directorio de inicio. Las salidas con esos nombres se sobrescriben en cada corrida; sus carpetas se crean si no existen.

## Configuración

Edita `python/modelo/parametros.py` y vuelve a ejecutar. Allí están `N` (10 000), `SEMILLA` (12 345), `INTERVALOS` (40), `TAMANOS_CONVERGENCIA` (100, 500, 1 000, 5 000 y 10 000), `REPETICIONES` (30), parámetros de distribuciones y constantes del LCG (`LCG_A`, `LCG_C`, `LCG_M`). `validar()` comprueba los límites antes de simular; los valores inválidos se muestran en consola.

Cada distribución inicia un generador nuevo con la misma semilla. La varianza es poblacional (divisor N). La convergencia usa semillas `SEMILLA + r * 1 000 003` para cada repetición `r`.

## Distribuciones implementadas

| Distribución | Parámetros predeterminados | Método |
| --- | --- | --- |
| Uniforme | a=2, b=6 | transformación directa |
| Beta | alfa=2, beta=5 | aceptación-rechazo |
| Erlang | k=3, tasa=0,5 | suma de exponenciales |
| Triangular | a=1, moda=3, b=8 | aceptación-rechazo |
| Exponencial | tasa=0,2 | transformada inversa |
| Gamma | forma=2,5, escala=2 | aceptación-rechazo |
| Poisson | lambda=4 | transformada inversa discreta |
| Johnson SU | gamma=-1, delta=2, xi=0, lambda=1 | transformación de normal estándar |
| Normal | mu=50, sigma=10 | aceptación-rechazo |

El LCG implementa `X(n+1) = (LCG_A * X(n) + LCG_C) mod LCG_M`. Sus resultados son deterministas con igual configuración; no es un generador criptográfico.

## Interpretación

- Las medidas muestrales se comparan con valores teóricos; diferencias pequeñas son esperables con muestras finitas.
- La tasa de aceptación depende de la envolvente del método y no mide por sí sola la calidad del generador.
- El error de convergencia no tiene que reducirse en cada corrida individual.
- Poisson es discreta; su gráfica representa frecuencias, no una densidad continua.

## Estructura

```text
practica10/
|-- README.md
|-- requirements.txt
|-- python/
|   |-- main.py
|   |-- controlador/controlador.py
|   |-- modelo/               # parámetros, LCG, distribuciones y estadísticas
|   `-- vista/                # consola, CSV y gráficas
|-- resultados/               # CSV generados
`-- graficas/                 # PNG generados
```

`modelo/simulador.py` coordina la simulación; `modelo/parametros.py` centraliza y valida valores; `controlador/controlador.py` ordena el flujo; `vista/` presenta y exporta resultados. `diagramaArquitectura.png` muestra la arquitectura.

## Pruebas y solución de problemas

No hay una suite de pruebas automatizadas en el proyecto. La validación de parámetros es parte de la aplicación, pero no sustituye pruebas automatizadas.

| Síntoma | Comprobación |
| --- | --- |
| `ModuleNotFoundError` con `matplotlib` | Activa `.venv` o usa su intérprete directo; instala `python -m pip install -r requirements.txt`. |
| No encuentra `requirements.txt` | Vuelve a la raíz del repositorio y ejecuta `cd practica10`. |
| No termina tras imprimir resultados | Cierra las ventanas de Matplotlib; la visualización es interactiva. |
| Error de validación | Revisa el nombre y los límites en el mensaje y `python/modelo/parametros.py`. |

[Volver a la guía general del repositorio](../README.md).
