# Práctica 2 — Simulación de crecimiento poblacional

Aplicación de consola que estima o permite definir una tasa de crecimiento y compara modelos continuo determinístico, discreto, estocástico y Euler con datos observados. Las gráficas y cálculos son locales.

[Índice de todas las prácticas](../README.md)

## Requisitos

- Python 3 y `pip`; el proyecto no especifica una versión mínima exacta.
- Sesión gráfica para ventanas de Matplotlib. En backend sin interfaz, el graficador puede guardar PNG en `graficas/`.
- Instala las dependencias declaradas en `requirements.txt`: NumPy, Matplotlib, PyQt6, SciPy y pandas. Algunas están marcadas para etapas posteriores, pero el archivo las incluye. No se requiere Java ni NetLogo para la ejecución actual.

Comprueba con `python3 --version` en Linux o `py -3 --version` en Windows. Dentro del entorno activo, `python --version` comprueba el intérprete que se usará.

## Instalación y ejecución

Ejecuta los comandos desde la raíz del repositorio:

**Linux (Bash):**

```bash
cd practica2
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

**Windows (PowerShell):**

```powershell
cd practica2
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

**Windows (CMD):**

```bat
cd practica2
py -3 -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python main.py
```

Si PowerShell bloquea la activación, aplica `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` solo a esa sesión y vuelve a activar. Alternativamente, ejecuta `.\.venv\Scripts\python.exe main.py` sin activar. Para salir del entorno virtual: `deactivate`.

## Menú

Ejecuta `python main.py` desde `practica2`; no hay argumentos CLI. El menú ofrece:

| Opción | Comportamiento |
| --- | --- |
| `1` | Estima la tasa con mínimos cuadrados y compara los cuatro modelos. |
| `2` | Solicita tasa `r`, ruido `sigma` y paso Euler `dt`, y ejecuta la comparación. |
| `3` | Grafica escenarios con tasas `0.12` y `-0.12`. |
| `4` | Analiza variabilidad estocástica para varios niveles de ruido. |
| `5` | Sustituye la serie ingresada por poblaciones separadas por comas. |
| `6` | Muestra los datos actuales y tasa estimada. |
| `0` | Sale. |

Las gráficas se abren con la configuración interactiva de Matplotlib o, si no hay backend gráfico, se escriben en `graficas/`. El programa no ofrece una opción de ruta de salida configurable; los PNG pueden reemplazarse al volver a generar los mismos nombres.

### Ejemplo de recorrido

1. Ejecuta `python main.py` desde `practica2`.
2. Elige `1` para ajustar `r` desde los datos actuales y comparar las salidas.
3. Cierra las figuras para volver al menú.
4. Elige `5` para reemplazar la serie, por ejemplo `100, 112, 130, 145, 160`.
5. Repite la opción `1` para ver el ajuste de la nueva serie o usa `2` para probar parámetros manuales.
6. Termina con `0`.

Los cambios de datos y parámetros existen solo durante la ejecución; cerrar el programa reinicia los valores predeterminados. La aplicación no importa datos desde archivo ni guarda la serie automáticamente.

## Modelo y organización

La tasa se ajusta con `log(P(t)) - log(P0) = r·t`, usando el primer dato como `P0` y observaciones separadas por una unidad temporal. Los valores observados deben ser positivos para el ajuste; la opción 2 permite proporcionar `r` manualmente. La tasa continua y la discreta no tienen la misma interpretación; la tasa discreta equivalente es `exp(r)-1`. En las validaciones del modelo discreto se requiere `r ≥ -1`; Euler exige `1 + r·dt ≥ 0`. Las tasas, `sigma` y `dt` deben ser valores numéricos finitos.

| Modelo | Regla que implementa | Interpretación |
| --- | --- | --- |
| Determinístico | `P(t)=P0·exp(r·t)` | Curva exponencial exacta para crecimiento continuo. |
| Discreto | `P(t+1)=P(t)·(1+r)` | Actualiza la población en pasos enteros; rechaza `r < -1`. |
| Estocástico | `P(t+1)=max(0, P(t)·(1+r)+ε)`, con `ε ~ Normal(0, sigma)` | Añade ruido aditivo reproducible con semilla. |
| Continuo (Euler) | `P(t+dt)=P(t)+dt·r·P(t)` | Aproxima el crecimiento continuo con paso `dt`. |

No se espera que las cuatro curvas coincidan: los pasos y el ruido alteran la dinámica. Las poblaciones pueden ser decimales. La implementación aleatoria usa semilla 42 por defecto para que una misma configuración sea repetible; cambiar `sigma` modifica la dispersión, no la tasa estimada.

- `main.py`: interfaz de menú.
- `aplicacion/servicio_simulacion.py`: coordinación, datos y ejecución de modelos.
- `dominio/`: parámetros y modelos matemáticos.
- `fabrica/modelo_factory.py`: selección de modelo.
- `infraestructura/graficador.py`: visualización.
- `tests/test_simulacion.py`: pruebas `unittest`.

La estructura separa dominio (modelos y parámetros), aplicación (coordinación de casos de uso), fábrica (creación de modelos) e infraestructura (gráficas). `main.py` es la única interfaz de usuario; no existe una API web ni una CLI con flags.

## Pruebas

Desde `practica2`, con dependencias instaladas y el entorno activo:

```bash
python -m unittest discover -s tests -v
```

La suite establece `MPLBACKEND=Agg` en el proceso de pruebas y usa un directorio temporal para las salidas gráficas. No se requiere iniciar el menú.

## Solución de problemas

- **No encuentra NumPy/Matplotlib**: activa `.venv` y ejecuta `python -m pip install -r requirements.txt` desde `practica2`.
- **La estimación falla con ceros o negativos**: el ajuste aplica logaritmo y requiere poblaciones estrictamente positivas; ingresa una tasa mediante la opción 2.
- **Parámetros rechazados**: usa números finitos; reduce `dt` si una tasa negativa hace que `1+r·dt` sea negativo.
- **No se ve una ventana**: revisa `graficas/` para PNG o ejecuta en un equipo con sesión gráfica.
