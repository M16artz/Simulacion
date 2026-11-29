# Práctica 2 — Simulación de crecimiento poblacional

Programa interactivo que ajusta una tasa de crecimiento a partir de datos
observados y compara cuatro modelos: determinístico continuo, discreto,
estocástico y Euler. Todo se ejecuta localmente en Python.

## 1. Requisitos previos

- **Python 3.10 o superior**.
- No se necesita Java ni NetLogo.
- Las dependencias están en `requirements.txt` (NumPy, Matplotlib y PyQt6,
  entre otras).

Comprueba Python:

```bash
# Linux / macOS
python3 --version

# Windows (PowerShell o CMD). Si no existe "python", usa "py -3"
python --version
py -3 --version
```

## 2. Crear el entorno virtual

Colócate en la carpeta de la práctica (la que contiene `main.py`):

**Linux / macOS:**

```bash
cd ~/Documents/Simulacion/practica2
python3 -m venv .venv
source .venv/bin/activate
```

**Windows (PowerShell):**

```powershell
cd $HOME\Documents\Simulacion\practica2
py -3 -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

**Windows (CMD):**

```bat
cd %USERPROFILE%\Documents\Simulacion\practica2
py -3 -m venv .venv
.venv\Scripts\activate.bat
```

Al activarlo, el prompt queda precedido por `(.venv)`. Si ya existe la carpeta
`env/` de ejecuciones anteriores, puedes activarla en lugar de crear `.venv`
(`source env/bin/activate` o `env\Scripts\Activate.ps1`).

## 3. Instalar dependencias

Con el entorno activado:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

En Linux, si `python` no está disponible fuera del entorno, usa
`python3 -m pip ...`.

## 4. Ejecutar la práctica

Desde `practica2`, con el entorno activado:

```bash
python main.py
```

Aparece el menú:

```text
=============================================
 SIMULACIÓN DE CRECIMIENTO POBLACIONAL
=============================================
1. Comparar los cuatro modelos
2. Modificar parámetros
3. Comparar crecimiento y decrecimiento
4. Analizar nivel de aleatoriedad
5. Introducir nuevos datos
6. Ver datos actuales
0. Salir
```

| Opción | Qué hace |
| --- | --- |
| **1** | Estima `r` con mínimos cuadrados y grafica los cuatro modelos junto con los datos observados. |
| **2** | Pide `r`, `sigma` y `dt` y vuelve a comparar los modelos con esos valores. |
| **3** | Genera las gráficas de crecimiento (`r = 0.12`) y decrecimiento (`r = -0.12`). |
| **4** | Muestra 15 repeticiones para `sigma = 0, 25, 75, 150` y analiza la aleatoriedad. |
| **5** | Reemplaza la serie observada: ingresa las poblaciones separadas por comas. |
| **6** | Imprime los datos actuales y la tasa estimada. |
| **0** | Termina el programa. |

### Ejemplo de sesión

```text
Seleccione una opción: 1     -> ajusta y grafica los modelos
Seleccione una opción: 2     -> r: 0.12 / sigma: 25 / dt: 0.1
Seleccione una opción: 5     -> 100, 112, 130, 145, 160
Seleccione una opción: 0     -> sale
```

Las gráficas se abren en una ventana. Si Matplotlib usa un backend sin interfaz
(por ejemplo en una máquina remota), se guardan automáticamente como PNG en
`graficas/`. También puedes exportarlas desde código con
`Graficador.comparar(..., ruta="archivo.png", mostrar=False)`.

## 5. Ejecutar las pruebas

```bash
python -m unittest discover -s tests -v
```

## 6. Salir del entorno

```bash
deactivate
```

Para empezar de cero, elimina `.venv` y repite los pasos 2 y 3.

## 7. Notas del modelo

- La tasa se estima con todos los datos mediante mínimos cuadrados sobre
  `log(P(t)) - log(P0) = r*t`, manteniendo `P0` igual al primer dato y
  suponiendo observaciones separadas por una unidad de tiempo. Por eso la curva
  ajustada no tiene que coincidir exactamente con la última observación.
- Todos los datos deben ser positivos para estimar `r`. Si hay ceros, usa la
  opción 2 del menú para indicar la tasa manualmente.
- La misma tasa se usa en los cuatro modelos. La tasa exponencial continua y la
  tasa relativa discreta tienen distinta interpretación: una tasa discreta
  equivalente es `exp(r) - 1`.
- El modelo discreto requiere `r >= -1`; Euler requiere `1 + r*dt >= 0`. Para
  tasas negativas, reduce `dt` si se rechaza la simulación. Los parámetros
  numéricos deben ser finitos y el tiempo debe ser un entero no negativo.

## 8. Solución de problemas

- **`ModuleNotFoundError: No module named 'numpy'` / `'matplotlib'`**: el
  entorno no está activado o no se instalaron las dependencias; repite los
  pasos 2 y 3.
- **`python: command not found`**: usa `python3` en Linux o `py -3` en Windows;
  dentro de `.venv` usa siempre `python`.
- **No aparece la ventana de gráficas**: ejecuta en un equipo con escritorio o
  comprueba que no se hayan guardado los PNG en `graficas/`.
