# Práctica 8 — Generación de variables aleatorias y transformada inversa

Práctica de simulación que genera variables uniformes `U(0,1)`, aplica la
**transformada inversa** para obtener variables exponenciales, compara las
medidas muestrales con los valores teóricos y experimenta con distintas tasas
`λ`. Los resultados se imprimen en consola y se muestran en tres gráficas
interactivas de Matplotlib.

## 1. Requisitos previos

- **Python 3.10 o superior**.
- Dependencias: `numpy`, `matplotlib` y `pandas` (ver `requirements.txt`).
- No se necesita Java ni NetLogo.

```bash
# Linux / macOS
python3 --version

# Windows (PowerShell o CMD): si no existe "python", usa "py -3"
python --version
py -3 --version
```

## 2. Crear y activar el entorno virtual

Desde la carpeta `practica8` (la que contiene `principal.py`):

**Linux / macOS:**

```bash
cd ~/Documents/Simulacion/practica8
python3 -m venv .venv
source .venv/bin/activate
```

**Windows (PowerShell):**

```powershell
cd $HOME\Documents\Simulacion\practica8
py -3 -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

**Windows (CMD):**

```bat
cd %USERPROFILE%\Documents\Simulacion\practica8
py -3 -m venv .venv
.venv\Scripts\activate.bat
```

Si ya existe `venv/` de ejecuciones anteriores, actívalo
(`source venv/bin/activate` o `venv\Scripts\Activate.ps1`) en lugar de crear
`.venv`.

## 3. Instalar dependencias

Con el entorno activado, desde `practica8`:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

En Linux, si `python` no existe fuera del entorno, usa `python3 -m pip ...`.

## 4. Ejecutar la práctica

Desde `practica8`, con el entorno activado:

```bash
python principal.py
```

La consola muestra, en orden:

1. Media y varianza de los uniformes generados.
2. Los primeros 10 exponenciales y la cantidad total generada (`λ = 0.5`).
3. La comparación de medidas teóricas y experimentales.
4. Una tabla con los resultados para `λ = 0.5, 1.0, 2.0`.

Después se abren **tres ventanas de gráficas**:

- distribución uniforme `U(0,1)`;
- histograma exponencial frente a la densidad teórica;
- comparación de las exponenciales para las tres tasas.

> Cierra cada ventana para que el programa continúe con la siguiente. En un
> entorno sin escritorio las ventanas pueden no aparecer; la práctica está
> pensada para ejecutarse con interfaz gráfica.

## 5. Configuración

Los parámetros están en `configuracion.py`:

| Constante | Valor | Significado |
| --- | --- | --- |
| `CANTIDAD_MUESTRA` | `10000` | Cantidad de uniformes generados. |
| `TASA_INICIAL` | `0.5` | Tasa `λ` usada en la transformada inversa principal. |
| `TASAS_EXPERIMENTO` | `(0.5, 1.0, 2.0)` | Tasas de la tabla y la gráfica comparativa. |
| `CANTIDAD_INTERVALOS` | `50` | Número de clases de los histogramas. |

Edita ese archivo y vuelve a ejecutar `python principal.py` para cambiar los
valores. El generador usa `np.random.default_rng()` sin semilla fija, por lo que
los números concretos cambian en cada ejecución; las conclusiones estadísticas
deben ser las mismas.

## 6. Estructura del proyecto

```text
practica8/
├── principal.py              # Punto de entrada
├── configuracion.py          # Parámetros de la práctica
├── dominio/
│   ├── distribuciones.py     # Transformada inversa y densidad exponencial
│   └── estadisticas.py       # Media, varianza y comparación
├── infraestructura/
│   └── generador.py          # Generación de uniformes con NumPy
├── presentacion/
│   ├── consola.py            # Salida en texto y tabla con pandas
│   └── graficas.py           # Gráficas con matplotlib
├── requirements.txt
└── README.md
```

## 7. Salir del entorno

```bash
deactivate
```

Para empezar de cero, elimina `.venv` y repite los pasos 2 y 3.

## 8. Solución de problemas

- **`ModuleNotFoundError: No module named 'numpy'` / `'pandas'` /
  `'matplotlib'`**: activa el entorno y ejecuta
  `python -m pip install -r requirements.txt`.
- **`python: command not found`**: usa `python3` en Linux o `py -3` en Windows;
  dentro de `.venv` usa `python`.
- **Se abre una sola gráfica y el programa se detiene**: cierra la ventana para
  habilitar la siguiente; `plt.show()` es bloqueante por diseño.
- **No aparecen las ventanas en Linux**: comprueba que haya un escritorio activo
  o instala el backend de Matplotlib adecuado para tu distribución.
