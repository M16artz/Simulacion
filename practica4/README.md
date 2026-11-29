# Práctica 4 — Modelo SIR (Python + NetLogo)

Simulación de un modelo **SIR** (susceptibles, infectados, recuperados) con
SimPy en Python y con NetLogo. La versión Python genera los CSV y la gráfica que
luego se comparan dentro de NetLogo.

## 1. Requisitos previos

- **Python 3.10 o superior** para la simulación Python.
- **NetLogo 7.x** si se desea ejecutar la parte de NetLogo (opcional para la
  simulación Python).
- No se necesita Java para la parte Python.

```bash
# Linux / macOS
python3 --version

# Windows (PowerShell o CMD): si no existe "python", usa "py -3"
python --version
py -3 --version
```

## 2. Crear y activar el entorno virtual

Desde la carpeta `practica4` (la que contiene `python_sir/`):

**Linux / macOS:**

```bash
cd ~/Documents/Simulacion/practica4
python3 -m venv .venv
source .venv/bin/activate
```

**Windows (PowerShell):**

```powershell
cd $HOME\Documents\Simulacion\practica4
py -3 -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

**Windows (CMD):**

```bat
cd %USERPROFILE%\Documents\Simulacion\practica4
py -3 -m venv .venv
.venv\Scripts\activate.bat
```

Si ya existe la carpeta `venv/` de ejecuciones anteriores, actívala en lugar de
crear `.venv` (`source venv/bin/activate` o `venv\Scripts\Activate.ps1`).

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

## 5. Ejecutar la parte de NetLogo

1. Abre `netlogo/SIR.nlogox` con **NetLogo 7.x**.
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

Las pruebas verifican los CSV generados, por lo que antes ejecuta la simulación
Python y exporta el CSV de NetLogo. Desde `practica4`:

```bash
python -m pip install pytest
python -m pytest tests -v
```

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
