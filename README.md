# Simulación — Diez prácticas de modelado y probabilidad

Repositorio académico con proyectos independientes de simulación: modelos de lluvia y población, colas, epidemias, generación pseudoaleatoria y distribuciones de probabilidad. Las prácticas usan Python; algunas comparan resultados con Java o NetLogo. No hay una aplicación única ni un comando que ejecute todas las prácticas.

## Elige una práctica

Cada enlace incluye sus requisitos, instalación, ejecución en Linux y Windows, configuración, salidas, pruebas y solución de problemas.

| Práctica | Proyecto | Tecnologías | Arranque desde su carpeta |
| --- | --- | --- | --- |
| [1](practica1/README.md) | Índice orientativo de posibilidad de lluvia | Python, Matplotlib | `python main.py` |
| [2](practica2/README.md) | Comparación de modelos de crecimiento poblacional | Python, NumPy, Matplotlib | `python main.py` |
| [3](practica3/README.md) | QueueLab: cola M/M/1 FIFO con interfaz web local | Python, SimPy, navegador | `python main.py` |
| [4](practica4/README.md) | Modelo epidemiológico SIR | Python, SimPy, Matplotlib; NetLogo opcional | Entrar en `python_sir` y ejecutar `python -m sir.presentacion.consola` |
| [5](practica5/README.md) | Generador congruencial lineal y comparación entre lenguajes | Python, Java, Matplotlib | `python python/principal.py` |
| [6](practica6/README.md) | Uniformidad: chi-cuadrado y Kolmogorov-Smirnov | Python, Matplotlib; Java para comparar | `python python/principal.py` |
| [7](practica7/README.md) | Estimación de π por Monte Carlo | Python, Java; Matplotlib opcional | `python python/principal.py`; después Java y el comparador |
| [8](practica8/README.md) | Uniformes y exponenciales por transformada inversa | Python, NumPy, pandas, Matplotlib | `python principal.py` |
| [9](practica9/README.md) | Muestreo por aceptación/rechazo | Python, NumPy, Matplotlib | `python principal.py` |
| [10](practica10/README.md) | Nueve distribuciones y estudio de convergencia | Python, Matplotlib | `python python/main.py` |

Los comandos de la tabla suponen que las dependencias ya están instaladas. En la práctica 5, Python compila y ejecuta Java automáticamente; en la 7 debes ejecutar Java y el comparador por separado.

## Requisitos generales

- **Python 3**, con `pip` y soporte para entornos virtuales (`venv`). No hay un archivo central que declare o garantice una versión mínima común ni una matriz de compatibilidad para todas las prácticas.
- **Git**, si vas a clonar el repositorio; también puedes descargar y extraer el código desde GitHub.
- **JDK**, con `java` y `javac` en `PATH`, para las comparaciones de las prácticas 5, 6 y 7. Un JRE sin compilador no es suficiente. Las guías de estas prácticas detallan sus requisitos.
- **NetLogo Desktop compatible con `SIR.nlogox`**, solo para la parte NetLogo y la validación cruzada de la práctica 4.
- **Escritorio gráfico** para las prácticas que abren ventanas de Matplotlib, o **navegador** para la 3. La práctica 4 guarda la gráfica sin abrir una ventana.
- Acceso a Internet durante la descarga e instalación de dependencias. La práctica 3 sirve sus recursos web localmente, sin Node ni un proceso de compilación frontend.

No hay un `requirements.txt` global. Usa un entorno virtual por práctica para no mezclar dependencias. Los archivos de requisitos contienen versiones mínimas o paquetes sin fijar; no constituyen un bloqueo exacto de versiones reproducibles.

## Obtener el código

Clonación por HTTPS (no requiere configurar una clave SSH):

```text
git clone https://github.com/M16artz/Simulacion.git
cd Simulacion
```

Si ya tienes una copia local, abre una terminal en esa carpeta y omite la clonación. Los ejemplos siguientes comienzan en la raíz `Simulacion/`; no asumen una ubicación concreta en Documentos o en el escritorio.

## Primera ejecución en Linux (Bash)

Ejemplo completo con la práctica 1:

```bash
python3 --version
cd practica1
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

Selecciona `1` en el menú para cargar las mediciones de ejemplo y mostrar la gráfica; cierra la ventana para volver al menú y elige `5` para salir. Al terminar:

```bash
deactivate
cd ..
```

Si falta `venv` o `pip`, instala el componente Python correspondiente mediante el gestor de paquetes de tu distribución. No uses `sudo pip` para instalar las dependencias del proyecto. Para errores de backend gráfico, consulta el README de la práctica y los paquetes de interfaz gráfica de tu distribución.

## Primera ejecución en Windows (PowerShell)

Ejemplo equivalente, comenzando en la raíz del repositorio:

```powershell
py -3 --version
cd practica1
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

Invocar directamente el intérprete del entorno evita tener que cambiar la política de ejecución de PowerShell. También puedes activar el entorno con `.\.venv\Scripts\Activate.ps1` y usar `python` como muestran las guías individuales. En CMD la activación se hace con `.venv\Scripts\activate.bat`, no con `source`.

Si no existe `py`, comprueba que Python esté instalado y que su lanzador esté disponible; si tienes un comando `python` válido, úsalo en lugar de `py -3` para crear el entorno. Finaliza con la opción `5` del menú y vuelve a la raíz con `cd ..`. Si activaste el entorno, ejecuta antes `deactivate`.

## Instalar las otras prácticas

Entra en la práctica elegida y crea su propio entorno virtual como en los ejemplos anteriores. Usa el comando correspondiente desde esa carpeta:

| Prácticas | Dependencias Python |
| --- | --- |
| 1, 2, 3, 8, 9 y 10 | `python -m pip install -r requirements.txt` |
| 4 | `python -m pip install -r python_sir/requirements.txt` |
| 5 | `python -m pip install -r python/requirements.txt` |
| 6 | `python -m pip install matplotlib` |
| 7 | Sin dependencias externas para el cálculo; `python -m pip install matplotlib` para las gráficas del comparador |

Con el intérprete explícito de Windows, sustituye `python` por `.\.venv\Scripts\python.exe`. En la práctica 4, después de entrar en `python_sir`, ese intérprete se encuentra en `..\.venv\Scripts\python.exe`.

No ejecutes `pip install -r requirements.txt` indiscriminadamente: las prácticas 6 y 7 no tienen ese archivo, y en la 4 y la 5 está en una subcarpeta.

## Uso y resultados

- **1 y 2:** menús de consola; los cambios de la sesión no se guardan como configuración permanente. La 1 muestra figuras; la 2 puede guardar PNG si usa un backend sin interfaz.
- **3:** abre `http://127.0.0.1:8501` tras iniciar el servidor. Mantén la terminal abierta y usa `Ctrl+C` para detenerlo. El CSV se descarga desde el navegador.
- **4:** genera CSV de SimPy y Euler en `netlogo/` y una figura en `results/`. Sus rutas predeterminadas dependen de ejecutar desde `python_sir/`. La comparación con NetLogo requiere exportar sus datos por separado.
- **5, 6 y 7:** exportan CSV y gráficas en `resultados/`; la 5 compila y lanza Java desde Python, mientras que la 6 y la 7 documentan comandos Java separados.
- **8:** imprime estadísticas y abre figuras interactivas; no exporta automáticamente esas ventanas.
- **9:** genera `aceptacion_m2.png` y `aceptacion_m3.png` junto al código de la práctica.
- **10:** genera tres CSV en `resultados/` y once PNG en `graficas/`, y muestra las figuras.

**Una nueva ejecución puede sobrescribir archivos de resultados existentes.** Conserva una copia de las evidencias que necesites o usa una ruta alternativa cuando la práctica ofrezca esa opción. No se requiere una base de datos, credenciales ni un archivo `.env` para los flujos descritos.

## Pruebas disponibles

Ejecuta cada comando desde la carpeta de su práctica, usando su entorno y dependencias:

| Práctica | Comando | Condiciones |
| --- | --- | --- |
| 2 | `python -m unittest discover -s tests -v` | No necesita iniciar el menú |
| 3 | `python -m unittest discover -s tests -v` | Dependencias instaladas |
| 4 | `python -m pytest tests -v` | Instalar `pytest`; generar antes los CSV Python y exportar el CSV NetLogo, como explica su guía |
| 6 | `python -m unittest discover -s python/pruebas -v` | Dependencias de la práctica instaladas |

Las prácticas 1, 5, 7, 8, 9 y 10 no incluyen una suite de pruebas automatizadas. Las comparaciones integradas Python/Java de la 5 y la 7 ayudan a comprobar resultados, pero no sustituyen una suite. No existe un ejecutor global de pruebas ni se garantiza que una ejecución correcta valide el modelo científico.

## Solución de problemas comunes

| Problema | Qué revisar |
| --- | --- |
| No se encuentra un módulo | Usa el Python del entorno correcto y reinstala las dependencias de esa práctica |
| No se encuentra el script o un archivo de requisitos | Verifica el directorio actual y la ruta que indica la guía individual |
| `javac` no existe | Instala un JDK y comprueba `javac -version` y `java -version` en la misma terminal |
| El programa parece no terminar | Puede estar esperando una opción del menú o que cierres una figura; la práctica 3 mantiene un servidor abierto |
| No aparecen ventanas gráficas | Comprueba si la práctica guarda PNG o necesita una sesión de escritorio; no todas tienen un modo sin interfaz |
| Falla la comparación SIR | Genera ambos CSV y conserva nombres, encabezados y ubicaciones esperados por las pruebas |
| El servidor web no inicia | Comprueba si otro proceso ocupa el puerto 8501; no hay un argumento CLI de puerto |

## Organización y alcance

Cada `practicaN/` contiene su código, documentación y, cuando corresponde, informes y resultados. No es necesario instalar el repositorio como un paquete Python. Los generadores y modelos tienen fines didácticos; los LCG no son apropiados para usos criptográficos y un ajuste o una prueba de uniformidad no demuestra aleatoriedad o validez universal.

Antes de proponer cambios, reproduce el caso desde la práctica correspondiente, conserva sus comandos de ejecución y ejecuta sus pruebas disponibles. No se encontró un archivo `LICENSE` en la raíz: no presupongas permisos de redistribución a partir de que el repositorio sea visible.
