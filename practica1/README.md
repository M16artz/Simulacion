# Simulador de lluvia — Práctica 1

Aplicación de consola que calcula un índice orientativo de posibilidad de lluvia a partir de hora, humedad, nubosidad y temperatura. Clasifica cada medición y abre una gráfica con los índices; no es un pronóstico meteorológico ni usa datos en tiempo real.

[Índice de todas las prácticas](../README.md)

## Requisitos

- Python 3 y `pip`. El repositorio no declara una versión mínima exacta; no se requiere una versión concreta como “la última”.
- Una sesión gráfica para mostrar la ventana de Matplotlib. En un servidor sin escritorio se pueden ejecutar los cálculos, pero `plt.show()` no ofrece una exportación automática.
- Dependencia: `matplotlib` (ver `requirements.txt`). No requiere Java, NetLogo ni `tkinter` instalado por `pip`.

Comprueba Python con `python3 --version` (Linux) o `py -3 --version` (Windows). Si ya estás dentro del entorno virtual, usa `python --version`.

## Instalación y ejecución

Abre una terminal en la raíz del repositorio y entra a esta carpeta:

**Linux (Bash):**

```bash
cd practica1
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

**Windows (PowerShell):**

```powershell
cd practica1
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

**Windows (CMD):**

```bat
cd practica1
py -3 -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python main.py
```

En PowerShell, si la activación está bloqueada, puede habilitarse solo para la terminal actual con `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` y volver a activar. No cambies la política global. También puedes omitir activación y llamar al intérprete de `.venv` directamente.

Mantén la terminal en `practica1` al ejecutar `python main.py`. Para cerrar, selecciona la opción 5 o usa `Ctrl+C`; después puedes ejecutar `deactivate`.

## Uso

El menú comienza con `cH=0.5`, `cN=0.3`, `cT=0.2` y una lista vacía:

| Opción | Acción |
| --- | --- |
| `1` | Añade las nueve mediciones de ejemplo (06:00–22:00), calcula sus índices y abre la gráfica. Repetirla agrega otra copia de las nueve. |
| `2` | Solicita nuevos coeficientes `cH`, `cN` y `cT` como números. |
| `3` | Recalcula y grafica todas las mediciones cargadas con los coeficientes vigentes. Antes de cargar datos avisa que no hay mediciones. |
| `4` | Restaura los coeficientes iniciales. |
| `5` | Sale. |

El programa no tiene opciones de línea de comandos ni guarda archivos de salida: los resultados se imprimen y la gráfica se muestra en una ventana.

### Ejemplo de recorrido

1. Ejecuta `python main.py` desde esta carpeta.
2. Elige `1` para agregar las mediciones de ejemplo. Se imprime cada entrada con humedad, nubosidad, temperatura, índice y categoría.
3. Cierra la ventana de la gráfica para regresar al menú.
4. Elige `2` para cambiar los tres pesos, por ejemplo `0.6`, `0.2`, `0.2`.
5. Elige `3` para recalcular las mediciones ya cargadas con esos pesos.
6. Usa `4` si quieres volver a los pesos iniciales; `5` termina la sesión.

Los cambios en el menú viven solo en la memoria del proceso. Al salir se pierden: no se guarda configuración, historial ni figura a disco. La opción 1 agrega, no reemplaza, por eso repetirla puede duplicar puntos al usar la opción 3.

## Modelo y estructura

El índice se calcula como `cH × humedad/100 + cN × nubosidad/100 + cT × factorTemperatura`. El factor de temperatura es 1.0 a 10 °C o menos, 0.1 a 28 °C o más, y varía linealmente entre esos extremos. La clasificación usa estos umbrales: menor que 0.40, “Sin lluvia”; 0.40 a menor que 0.60, “Baja posibilidad”; 0.60 a menor que 0.75, “Lluvia probable”; desde 0.75, “Lluvia”. Los coeficientes son configurables y la aplicación no valida que sumen 1.

Ejemplo con una medición de 06:00 (`humedad=65`, `nubosidad=40`, `temperatura=14`) y los coeficientes iniciales: el factor térmico es `0.8`, así que el índice es `0.5×0.65 + 0.3×0.40 + 0.2×0.8 = 0.605`, clasificado como “Lluvia probable”. Es un puntaje didáctico: humedad/nubosidad se dividen por 100 sin limitar el rango y no hay calibración contra observaciones meteorológicas.

- `main.py`: menú, mediciones de ejemplo y flujo de interacción.
- `modelo.py`: entidad de medición y cálculo del índice.
- `presentacion.py`: clasificación del índice.
- `graficador.py`: visualización con Matplotlib.
- `requirements.txt`: dependencia Python.

El programa está organizado en módulos pequeños, no en un paquete instalable. Los ejemplos parten de `practica1` para que `python main.py` encuentre el archivo. También puedes ejecutar una ruta explícita al script desde otra carpeta; Python incorpora el directorio del script a la búsqueda de sus módulos locales.

## Verificación

No hay una suite de pruebas automatizadas en esta carpeta. La verificación manual es iniciar `python main.py`, elegir `1`, confirmar que se imprimen nueve mediciones y que aparece una gráfica, y terminar con `5`. Esta comprobación requiere entorno gráfico y no fue ejecutada como parte de esta guía.

## Solución de problemas

- **`ModuleNotFoundError: matplotlib`**: confirma que el entorno `.venv` está activo e instala `python -m pip install -r requirements.txt` desde `practica1`.
- **`python` no se reconoce**: en Linux usa `python3` para crear el entorno; en Windows usa `py -3`. Dentro del entorno activo, el comando normal es `python`.
- **PowerShell no permite activar**: usa la excepción de proceso indicada arriba o llama `.\.venv\Scripts\python.exe main.py` sin activar.
- **No aparece la gráfica**: Matplotlib abre una ventana y espera a que se cierre. Ejecuta en una sesión de escritorio; `tkinter` no se instala con `pip` como dependencia de este proyecto.
