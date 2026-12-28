# Práctica 4 — Modelo SIR (Python + NetLogo)

Simulación de un modelo **SIR** (susceptibles, infectados, recuperados) con
SimPy en Python y con NetLogo. La versión Python genera los CSV y la gráfica que
luego se comparan dentro de NetLogo.

[Índice de todas las prácticas](../README.md)

## 1. Requisitos previos

- **Python 3** para la simulación Python. El proyecto no fija una versión mínima
  exacta.
- NetLogo Desktop que pueda abrir `netlogo/SIR.nlogox` si se desea ejecutar la
  parte NetLogo. El repositorio no documenta una versión probada (opcional para
  la simulación Python).
- No se necesita Java para la parte Python. Para la suite de pruebas también se
  requiere `pytest`, que no aparece en `python_sir/requirements.txt`.

```bash
# Linux / macOS
python3 --version

# Windows (PowerShell o CMD): si no existe "python", usa "py -3"
python --version
py -3 --version
```

## 2. Crear y activar el entorno virtual

Desde la raíz del repositorio, entra a `practica4` (la que contiene `python_sir/`):

**Linux / macOS:**

```bash
cd practica4
python3 -m venv .venv
source .venv/bin/activate
```

**Windows (PowerShell):**

```powershell
cd practica4
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Windows (CMD):**

```bat
cd practica4
py -3 -m venv .venv
.venv\Scripts\activate.bat
```

Si ya existe la carpeta `venv/` de ejecuciones anteriores, actívala en lugar de
crear `.venv` (`source venv/bin/activate` o `venv\Scripts\Activate.ps1`).

Si PowerShell bloquea la activación, no es necesario cambiar políticas: desde `practica4` instala con `.\.venv\Scripts\python.exe -m pip install -r python_sir/requirements.txt`; después de entrar en `python_sir`, ejecuta `..\.venv\Scripts\python.exe -m sir.presentacion.consola`.

## 3. Instalar dependencias

Con el entorno activado, **desde `practica4`**:

```bash
python -m pip install --upgrade pip
python -m pip install -r python_sir/requirements.txt
```

Se instalan `simpy>=4.1,<5` y `matplotlib>=3.7,<4`. La gráfica se guarda con el
backend `Agg`, así que funciona también sin escritorio.

## 4. Ejecutar la simulación Python

Entra en `python_sir` (ahí está el paquete `sir`) y ejecuta:

```bash
cd python_sir
python -m sir.presentacion.consola
```

La ejecución imprime los valores iniciales, las derivadas y `R0`, y genera:

- `netlogo/resultados_python.csv` (conteos enteros simulados con SimPy),
- `netlogo/resultados_euler_python.csv` (referencia matemática con Euler),
- `results/grafica_python.png`.

Opciones disponibles:

```bash
python -m sir.presentacion.consola --semilla 42 \
  --csv ../netlogo/resultados_python.csv \
  --grafica ../results/grafica_python.png
```

| Opción | Valor por defecto | Descripción |
| --- | --- | --- |
| `--semilla`, `--seed` | `42` | Semilla de la simulación. |
| `--csv` | `../netlogo/resultados_python.csv` | Ruta del CSV principal. |
| `--grafica`, `--plot` | `../results/grafica_python.png` | Ruta de la gráfica. |

Las rutas por defecto son relativas a `python_sir`: ejecuta siempre desde ahí o
indica rutas absolutas. El CSV de Euler se escribe junto al CSV principal.
Los archivos destino se abren para escritura y se reemplazan si ya existen.

## Modelo SIR

La población se divide en susceptibles `S`, infectados `I` y recuperados `R`.
La referencia diferencial usa `dS/dt = -βSI/N`, `dI/dt = βSI/N - γI` y
`dR/dt = γI`, con `R0 = β/γ`. La simulación Python es estocástica por persona,
con pasos discretos, semilla reproducible y conteos enteros que conservan la
población. La exportación de Euler es una referencia matemática en valores
decimales; no reemplaza los conteos simulados. NetLogo es una interfaz separada
que permite comparar los datos importados/exportados.

La configuración epidemiológica está en `python_sir/sir/dominio/modelo.py` (`ConfiguracionSIR`); la CLI solo permite cambiar semilla y rutas. `sir/aplicacion/` contiene los simuladores, `sir/infraestructura/` exporta CSV y gráficas, `netlogo/` contiene el modelo y los CSV, y `tests/` comprueba los resultados exportados.

## 5. Ejecutar la parte de NetLogo (opcional)

1. Abre `netlogo/SIR.nlogox` con NetLogo Desktop compatible con el archivo.
2. Pulsa **`preparar`**.
3. Pulsa **`avanzar`** y espera a que la simulación llegue al paso 100.
4. Pulsa **`exportar-netlogo`** para generar `netlogo/resultados_netlogo.csv`.
5. Para comparar con Python, comprueba que exista
   `netlogo/resultados_python.csv`, pulsa **`cargar-python`** y después
   **`actualizar-graficas-importadas`**.

La interfaz incluye los botones `preparar`, `avanzar`, `cargar-python`,
`exportar-netlogo` y `actualizar-graficas-importadas`, además de los gráficos
`SIR NetLogo`, `SIR Python`, `Comparacion infectados`,
`Comparacion susceptibles` y `Comparacion recuperados`.

## 6. Ejecutar las pruebas

La aplicación Python puede ejecutarse y exportar sus archivos sin NetLogo. La
suite completa sí depende de archivos CSV de ambas implementaciones: primero
genera los CSV de Python con el paso 4 y exporta `resultados_netlogo.csv` desde
NetLogo con el paso 5. Los tests leen rutas fijas dentro de `netlogo/`; una
ejecución manual de NetLogo es necesaria si ese archivo no está presente.

Instala el ejecutor de pruebas en el entorno virtual y, desde `practica4`, corre:

```bash
python -m pip install pytest
python -m pytest tests -v
```

`pytest` no está listado como dependencia de ejecución en
`python_sir/requirements.txt`. Las pruebas validan que cada CSV tenga 101 filas,
encabezados/valores esperados y conserve la población total; no regeneran datos
ni configuran NetLogo por sí mismas. NetLogo debe poder abrir el modelo y
exportar el CSV en la plataforma usada.

## 7. Salir del entorno

```bash
deactivate
```

## 8. Solución de problemas

- **`No module named sir`**: estás ejecutando desde `practica4` en lugar de
  `practica4/python_sir`; cambia al directorio correcto.
- **Falta `resultados_netlogo.csv` al ejecutar las pruebas**: exporta primero
  los resultados desde NetLogo con el botón `exportar-netlogo`.
- **`python: command not found`**: usa `python3` en Linux o `py -3` en Windows.
