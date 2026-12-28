# Práctica 3 — QueueLab: simulador M/M/1 animado

Simulador de una cola **M/M/1 FIFO** con **SimPy**. Muestra una cinta
transportadora animada, métricas, eventos y gráficos sincronizados con el
tiempo *simulado*. La interfaz web es local y no requiere Internet.

[Índice de todas las prácticas](../README.md)

## 1. Requisitos previos

- **Python 3**; no se declara una versión mínima exacta en el proyecto.
- Un navegador moderno (Chrome, Edge, Firefox, etc.).
- No se necesita Java, Node ni servicios en la nube.

```bash
# Linux / macOS
python3 --version

# Windows (PowerShell o CMD): si no existe "python", usa "py -3"
python --version
py -3 --version
```

## 2. Crear y activar el entorno virtual

Abre la terminal en la raíz del repositorio. Los comandos siguientes entran en la carpeta de la práctica (la que contiene `main.py`):

**Linux / macOS:**

```bash
cd practica3
python3 -m venv .venv
source .venv/bin/activate
```

**Windows (PowerShell):**

```powershell
cd practica3
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Windows (CMD):**

```bat
cd practica3
py -3 -m venv .venv
.venv\Scripts\activate.bat
```

El prompt queda precedido por `(.venv)`. Si ya existe `venv/` o `.venv/` de
ejecuciones anteriores, puedes activarlo directamente
(`source venv/bin/activate` o `venv\Scripts\Activate.ps1`) en lugar de crear uno
nuevo. En PowerShell, si la activación está bloqueada, usa
`Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` solo para la sesión
actual; también puedes invocar `.\.venv\Scripts\python.exe main.py` sin activar.

## 3. Instalar dependencias

Con el entorno activado:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

La única dependencia externa es `simpy>=4.1,<5`; el servidor HTTP y la interfaz
usan la biblioteca estándar de Python.

## 4. Ejecutar la práctica

Desde `practica3`, con el entorno activado:

```bash
python main.py
```

Se imprime:

```text
Simulador disponible en http://127.0.0.1:8501
```

Abre **http://127.0.0.1:8501** en el navegador. Para detener el servidor,
pulsa **Ctrl + C** en la terminal. Si el puerto 8501 está ocupado, esta versión
no expone una opción de puerto en la CLI. Cambia el argumento `puerto` de
`serve()` en `presentation/server.py` solo si modificas el código, y abre el
nuevo puerto.

## 5. Cómo usar la interfaz

- Ingresa `λ` (tasa de llegada), `μ` (tasa de servicio), duración y semilla, y
  pulsa el botón de simulación.
- Usa **pausar / continuar / reiniciar**, cambia la velocidad y desplázate por
  la línea temporal. La reproducción es una animación de los eventos ya
  simulados: **no vuelve a simular**.
- Observa la cinta (cola + servidor), el reloj de simulación, las gráficas de
  longitud de cola y espera media, la tabla de eventos y la comparación de
  escenarios `(2, 3)`, `(2.5, 3)` y `(2.9, 3)`.
- El botón de exportación descarga los eventos de paquetes atendidos en CSV.

## 6. Ejecutar las pruebas

```bash
python -m unittest discover -s tests -v
```

## 7. Salir del entorno

```bash
deactivate
```

## 8. Arquitectura por capas

```text
practica3/
├── main.py                         # Punto de entrada
├── domain/
│   ├── models.py                   # Contratos y validación
│   └── queueing.py                 # Fórmulas teóricas
├── application/
│   └── use_cases.py                # Simular y comparar escenarios
├── infrastructure/
│   └── simpy_engine.py             # Adaptador de eventos discretos SimPy
├── presentation/
│   ├── server.py                   # Adaptador API HTTP con stdlib
│   └── static/
│       ├── index.html              # Interfaz
│       ├── styles.css              # Cinta animada y diseño responsivo
│       └── app.js                  # Reproductor, canvas y CSV
├── tests/
│   ├── test_domain.py
│   └── test_integration.py
└── requirements.txt
```

Dependencias: `presentation → application → domain`;
`application → infrastructure` (adaptador SimPy); `infrastructure → domain`.
El navegador consulta la API sin conocer SimPy. Para sustituir SimPy por otro
motor, cambia `MM1Engine` sin modificar el modelo matemático.

## 9. Fundamento y funcionamiento

- Eventos de **llegada**, **inicio de servicio**, **salida** y **fin**.
- Intervalos entre llegadas `Exp(λ)` y servicio `Exp(μ)`, con semilla
  reproducible.
- Recurso SimPy de capacidad uno; solicitudes en cola FIFO.
- Conteo de llegadas, atendidos, cola, utilización y registro de eventos en
  tiempo simulado.
- Gráficas Canvas en vivo sin CDN: longitud de cola y media de espera.
- Tabla dinámica que contrasta **ρ, L, Lq, W y Wq** teóricos con sus
  estimaciones simuladas.

Para `λ < μ`: `ρ=λ/μ`, `L=λ/(μ−λ)`, `Lq=λ²/[μ(μ−λ)]`, `W=1/(μ−λ)` y
`Wq=λ/[μ(μ−λ)]`.

> **Corrección de la guía**: una línea del fundamento teórico invierte `ρ`; el
> pseudocódigo de la misma guía indica `ρ=λ/μ`. Aquí se usa la fórmula correcta.

Estadística simulada:

- `Lq_sim = (∫Q(t)dt)/T`; `L_sim = (∫N(t)dt)/T`.
- `ρ_sim = (tiempo ocupado del servidor)/T`.
- `Wq_sim` y `W_sim`: promedios de los paquetes cuyo servicio **terminó** al
  finalizar el horizonte, para no contar tiempos incompletos como cero.
- `throughput = paquetes completados/T`; `pending = llegadas − completados`.

**Limitaciones experimentales:** se detienen las llegadas y la observación al
alcanzar el horizonte `T`, aunque queden paquetes pendientes. Las métricas
teóricas son de largo plazo y pueden diferir, especialmente con `λ ≈ μ`, por
transitorios, varianza aleatoria y censura de servicios pendientes. Para
estimaciones mejores: más duración, varias semillas, intervalos de confianza
y/o un periodo de calentamiento. Las unidades de tasas y tiempo son arbitrarias
pero coherentes (p. ej., paquetes/minuto y minutos). No confundir velocidad de
reproducción con tiempo de simulación.

## 10. Preguntas de control (resumen)

M/M/1: primera M, llegadas Poisson / entre llegadas exponencial; segunda M,
servicios exponenciales; 1, un único servidor. `λ` llegadas por unidad de
tiempo, `μ` servicios por unidad de tiempo. `ρ=λ/μ` mide carga; si `λ ≥ μ`, no
existe equilibrio estacionario con espera finita. `W` incluye servicio; `Wq` es
solo espera. `L` incluye cola + servicio; `Lq`, solo cola. La exponencial modela
tiempos sin memoria. Con `λ → μ⁻` crecen las esperas y la longitud de cola;
SimPy realiza eventos discretos, no impone una distribución por sí mismo: la
distribución se elige en `rng.expovariate`. Los resultados simulados difieren
por horizonte finito y aleatoriedad. Si `λ > μ` indefinidamente, la cola crece
sin límite en promedio.

## 11. Salidas y solución de problemas

Los resultados se mantienen en la interfaz durante la sesión; el CSV se guarda mediante la descarga del navegador, no en una carpeta de resultados del servidor. No hay argumentos CLI para configurar tasas o semillas: se ingresan en la interfaz.

- **No encuentra SimPy:** instala `python -m pip install -r requirements.txt` con el intérprete del entorno de esta práctica.
- **Puerto ocupado:** detén tu ejecución anterior si sigue abierta o revisa el puerto configurado en `serve()`; no finalices procesos ajenos sin identificarlos.
- **No abre la página:** mantén el servidor activo y usa exactamente `http://127.0.0.1:8501` en el mismo equipo.
- **PowerShell bloquea la activación:** sin cambiar políticas, instala con `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` y ejecuta `.\.venv\Scripts\python.exe main.py`.
