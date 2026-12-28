# Práctica 9 — Aceptación/rechazo

Generación de variables con el método de **aceptación/rechazo** para una
densidad objetivo proporcional a `x^(M-1)` en `[0,1)`. Se ejecuta para
`M = 2` (principal) y `M = 3` (complementaria) con tamaños de candidatos
`N = 1000, 5000, 10000`, usando semilla `42` para que los resultados sean
reproducibles.

## 1. Requisitos previos

- **Python 3**. El repositorio no declara una versión mínima ni una matriz de versiones probadas.
- Dependencias: `numpy` y `matplotlib` (ver `requirements.txt`).
- No se necesita Java ni NetLogo.

```bash
# Linux / macOS
python3 --version

# Windows (PowerShell o CMD): si no existe "python", usa "py -3"
python --version
py -3 --version
```

## 2. Crear y activar el entorno virtual

Abre una terminal en la raíz del repositorio. Los comandos siguientes entran en `practica9` (la carpeta que contiene `principal.py`):

**Linux / macOS:**

```bash
cd practica9
python3 -m venv .venv
source .venv/bin/activate
```

**Windows (PowerShell):**

```powershell
cd practica9
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Si no deseas activar el entorno o PowerShell bloquea el script de activación, usa su intérprete directamente (desde `practica9`):

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe python\principal.py
```

**Windows (CMD):**

```bat
cd practica9
py -3 -m venv .venv
.venv\Scripts\activate.bat
```

Si ya existe `venv/` de ejecuciones anteriores, actívalo
(`source venv/bin/activate` o `venv\Scripts\Activate.ps1`) en lugar de crear
`.venv`.

## 3. Instalar dependencias

Con el entorno activado, desde `practica9`:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

En Linux, si `python` no existe fuera del entorno, usa `python3 -m pip ...`.

## 4. Ejecutar la práctica

Desde `practica9`, con el entorno activado:

```bash
python principal.py
```

La consola imprime para cada constante `M`:

```text
M = 2; eficiencia teorica = 50.00%
       N    Aceptados   Rechazados   Eficiencia (%)
    1000         ...          ...              ...
    5000         ...          ...              ...
   10000         ...          ...              ...
```

Después guarda dos figuras en la raíz de la práctica:

- `aceptacion_m2.png` (práctica principal, `M = 2`);
- `aceptacion_m3.png` (complementaria, `M = 3`).

Cada figura contiene, para los tres tamaños de muestra, un histograma de los
valores aceptados frente a la densidad teórica y un gráfico de dispersión de
candidatos aceptados/rechazados con la curva criterio `u = x^(M-1)`.

Las figuras se sobrescriben en cada ejecución. Como la semilla es fija, los
resultados numéricos son idénticos entre corridas y entre máquinas.

## 5. Configuración

Los parámetros están en `configuracion.py`:

| Constante | Valor | Significado |
| --- | --- | --- |
| `CANTIDADES` | `(1000, 5000, 10000)` | Cantidades de candidatos por corrida. |
| `CONSTANTES` | `(2, 3)` | Valores de `M` a ejecutar. |
| `SEMILLA` | `42` | Semilla del generador NumPy. |
| `INTERVALOS` | `30` | Número de clases de los histogramas. |

Edita ese archivo y vuelve a ejecutar `python principal.py` para cambiar los
valores.

## 6. Estructura del proyecto

```text
practica9/
├── principal.py                  # Punto de entrada
├── configuracion.py              # Parámetros de la práctica
├── aplicacion/practica.py        # Orquestación
├── dominio/
│   ├── aceptacion_rechazo.py     # Algoritmo y resultados
│   └── distribuciones.py         # Densidad objetivo
├── infraestructura/generador.py  # Generador NumPy con semilla fija
├── presentacion/
│   ├── consola.py                # Tabla de resultados
│   └── graficas.py               # Figuras PNG
├── APE_009_Aceptacion_Rechazo.tex # Informe en LaTeX (opcional)
├── requirements.txt
└── README.md
```

El informe `APE_009_Aceptacion_Rechazo.tex` se puede compilar con
`pdflatex APE_009_Aceptacion_Rechazo.tex` si tienes TeX Live (Linux) o MiKTeX
(Windows) instalado. No es necesario para ejecutar la simulación.

## 7. Salir del entorno

```bash
deactivate
```

## 8. Solución de problemas

- **`ModuleNotFoundError: No module named 'numpy'` / `'matplotlib'`**: activa
  el entorno y ejecuta `python -m pip install -r requirements.txt`.
- **`python: command not found`**: usa `python3` en Linux o `py -3` en Windows;
  dentro de `.venv` usa `python`.
- **No se crean las PNG**: las imágenes se guardan en la raíz de `practica9`
  (calculada a partir de la ubicación de `principal.py`), no en el directorio
  desde el que se invoca el script; revisa esa carpeta.

No se incluye una suite de pruebas automatizadas. La ejecución presenta tablas en consola y guarda `aceptacion_m2.png` y `aceptacion_m3.png` en la raíz de `practica9`; las reemplaza al volver a ejecutar. No abre una ventana gráfica. La semilla fija en `configuracion.py` hace repetible la secuencia con la misma configuración.

El informe LaTeX es opcional y no participa en la ejecución Python. No se necesita Java.

[Volver a la guía general del repositorio](../README.md).
